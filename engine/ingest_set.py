#!/usr/bin/env python3
"""
MTG Brain Hub — Layer 1 Scryfall Set Ingestion Engine (engine/ingest_set.py)

Fetches official tabletop booster-legal cards (`e:<set> is:booster -t:basic -is:digital`),
rulings (via Scryfall bulk rulings cache), created tokens, and Scryfall Oracle Tags (`otag`),
writing canonical Layer 1 records keyed by `oracle_id` and `(set_code, collector_number)`
to `sets/<set_code>/cards.json`.

Non-destructive: preserves existing Layer 2 notes, interactions, Layer 3 audit verdicts,
and 17Lands telemetry when re-run.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USER_AGENT = "MTG-Brain-Hub/1.0 (https://github.com/River31333/mtg-brain-hub)"
SCRYFALL_API = "https://api.scryfall.com"

# High-signal Scryfall Oracle Tags for Limited, Cube, Jumpstart, Battle Box & 5-Signal Audits
ORACLE_TAGS_TO_QUERY = [
    "removal",
    "removal-creature",
    "removal-artifact",
    "removal-enchantment",
    "removal-exile",
    "sweeper",
    "counterspell",
    "combat-trick",
    "burn",
    "card-advantage",
    "draw",
    "cantrip",
    "loot",
    "rummage",
    "discard",
    "ramp",
    "mana-dork",
    "mana-rock",
    "fixing",
    "tutor",
    "land-destruction",
    "graveyard-hate",
    "reanimate",
    "recursion",
    "token-generator",
    "evasion",
    "lifegain",
    "flicker",
    "sacrifice-outlet",
    "mana-sink",
    "synergy-artifact",
    "synergy-enchantment",
    "synergy-graveyard",
    "synergy-vehicle",
    "synergy-discard",
]

# Non-creature subtypes to exclude when parsing creature types from type_line
NON_CREATURE_SUBTYPES = {
    "Vehicle",
    "Equipment",
    "Aura",
    "Food",
    "Treasure",
    "Clue",
    "Blood",
    "Map",
    "Powerstone",
    "Junk",
    "Saga",
    "Class",
    "Case",
    "Room",
    "Plains",
    "Island",
    "Swamp",
    "Mountain",
    "Forest",
    "Desert",
    "Gate",
    "Locus",
    "Cave",
    "Sphere",
    "Town",
    "Urza's",
    "Mine",
    "Power-Plant",
    "Tower",
    "Arcane",
    "Trap",
    "Lesson",
    "Adventure",
    "Omen",
    "Shrine",
    "Background",
    "Curse",
    "Rune",
    "Cartouche",
    "Role",
    "Fortification",
    "Attraction",
    "Contraption",
    "Bobblehead",
    "Spacecraft",
}


def scryfall_get(url: str, delay: float = 0.1) -> Any:
    """Perform a polite GET request to Scryfall with retry on 429/5xx."""
    time.sleep(delay)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                wait = 1.0 * (attempt + 1)
                print(f"  [retry {attempt+1}] HTTP {e.code} on {url}, waiting {wait}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            raise
    return None


def fetch_search_all(query: str) -> list[dict[str, Any]]:
    """Fetch all pages of a Scryfall search query."""
    encoded = urllib.parse.quote(query)
    url = f"{SCRYFALL_API}/cards/search?q={encoded}&order=set&unique=cards"
    cards: list[dict[str, Any]] = []
    while url:
        data = scryfall_get(url)
        if not data or data.get("object") == "error":
            break
        cards.extend(data.get("data", []))
        url = data.get("next_page") if data.get("has_more") else None
    return cards


def fetch_rulings_index(cache_dir: Path, target_oracle_ids: set[str]) -> dict[str, list[dict[str, str]]]:
    """Download/cache Scryfall bulk rulings and index by oracle_id for target cards."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    bulk_file = cache_dir / "rulings.json"

    # Refresh bulk rulings if missing or older than 7 days
    needs_download = True
    if bulk_file.exists():
        age_days = (time.time() - bulk_file.stat().st_mtime) / 86400
        if age_days < 7:
            needs_download = False

    if needs_download:
        print("Fetching Scryfall bulk rulings metadata...")
        meta = scryfall_get(f"{SCRYFALL_API}/bulk-data/rulings")
        if meta and meta.get("download_uri"):
            print(f"Downloading bulk rulings to {bulk_file} (cached, gitignored)...")
            req = urllib.request.Request(meta["download_uri"], headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=120) as resp, open(bulk_file, "wb") as out:
                out.write(resp.read())

    rulings_by_oracle: dict[str, list[dict[str, str]]] = {}
    if bulk_file.exists():
        with open(bulk_file, "r", encoding="utf-8") as f:
            all_rulings = json.load(f)
        for r in all_rulings:
            oid = r.get("oracle_id")
            if oid in target_oracle_ids:
                rulings_by_oracle.setdefault(oid, []).append(
                    {
                        "published_at": r.get("published_at", ""),
                        "source": r.get("source", ""),
                        "comment": r.get("comment", ""),
                    }
                )
    return rulings_by_oracle


def fetch_oracle_tags(set_code: str, base_query: str) -> dict[str, list[str]]:
    """Query Scryfall for each curated Oracle Tag within the set and map oracle_id -> [otags]."""
    tags_by_oracle: dict[str, list[str]] = {}
    print(f"Querying {len(ORACLE_TAGS_TO_QUERY)} Scryfall Oracle Tags for {set_code.upper()}...")
    for otag in ORACLE_TAGS_TO_QUERY:
        q = f"{base_query} otag:{otag}"
        matches = fetch_search_all(q)
        for c in matches:
            oid = c.get("oracle_id")
            if oid:
                tags_by_oracle.setdefault(oid, []).append(otag)
    return tags_by_oracle


def parse_color_bucket(card: dict[str, Any]) -> str:
    """Assign card to one of the 8 MTG Brain color buckets: W, U, B, R, G, Multi, Colorless, Land."""
    type_line = card.get("type_line", "")
    if "Land" in type_line.split("//")[0]:
        return "Land"
    colors = card.get("colors")
    if colors is None and card.get("card_faces"):
        # Double-faced card: union of face colors
        seen = []
        for face in card["card_faces"]:
            for col in face.get("colors", []):
                if col not in seen:
                    seen.append(col)
        colors = seen
    colors = colors or []
    if len(colors) == 0:
        return "Colorless"
    if len(colors) > 1:
        return "Multi"
    return colors[0]


def parse_type_info(type_line: str) -> tuple[list[str], list[str], list[str]]:
    """Extract supertypes, card_types, and actual creature_types from a type_line."""
    supertypes: list[str] = []
    card_types: list[str] = []
    creature_types: list[str] = []

    known_supertypes = {"Legendary", "Basic", "Snow", "World", "Ongoing"}
    known_card_types = {
        "Creature",
        "Instant",
        "Sorcery",
        "Artifact",
        "Enchantment",
        "Planeswalker",
        "Land",
        "Battle",
        "Kindred",
        "Tribal",
    }

    for face_tl in type_line.split("//"):
        parts = [p.strip() for p in face_tl.split("—")]
        left_tokens = parts[0].split()
        is_creature_face = "Creature" in left_tokens or "Kindred" in left_tokens or "Tribal" in left_tokens

        for tok in left_tokens:
            if tok in known_supertypes and tok not in supertypes:
                supertypes.append(tok)
            elif tok in known_card_types and tok not in card_types:
                card_types.append(tok)

        if len(parts) > 1 and is_creature_face:
            for sub in parts[1].split():
                if sub not in NON_CREATURE_SUBTYPES and sub not in creature_types:
                    creature_types.append(sub)

    return supertypes, card_types, creature_types


def extract_oracle_text(card: dict[str, Any]) -> str:
    if card.get("oracle_text") is not None:
        return card["oracle_text"]
    if card.get("card_faces"):
        return "\n//\n".join(
            f"{f.get('name', '')}: {f.get('oracle_text', '')}" for f in card["card_faces"]
        )
    return ""


def extract_image_uri(card: dict[str, Any]) -> str | None:
    if card.get("image_uris"):
        return card["image_uris"].get("normal") or card["image_uris"].get("small")
    if card.get("card_faces") and card["card_faces"][0].get("image_uris"):
        iu = card["card_faces"][0]["image_uris"]
        return iu.get("normal") or iu.get("small")
    return None


def extract_created_tokens(card: dict[str, Any]) -> tuple[list[dict[str, str]], list[str]]:
    """Extract created tokens from Scryfall all_parts and parse any token creature types."""
    tokens: list[dict[str, str]] = []
    token_creature_types: list[str] = []
    seen: set[tuple[str, str]] = set()

    for part in card.get("all_parts", []):
        if part.get("component") == "token":
            name = part.get("name", "")
            tl = part.get("type_line", "")
            key = (name, tl)
            if key not in seen:
                seen.add(key)
                tokens.append(
                    {
                        "id": part.get("id", ""),
                        "name": name,
                        "type_line": tl,
                    }
                )
                _, _, t_ctypes = parse_type_info(tl)
                for ct in t_ctypes:
                    if ct not in token_creature_types:
                        token_creature_types.append(ct)
    return tokens, token_creature_types


def check_battle_box_eligible(card_types: list[str], otags: list[str], oracle_text: str) -> tuple[bool, list[str]]:
    """
    AGENTS.md Section 4 Battle Box (Danger Room) hard-cuts:
    - Library search / tutors
    - Land destruction
    - Mana ramp (land-fetching / mana acceleration)
    - Lands (outside-the-game 10-land station is used instead)
    """
    reasons: list[str] = []
    if "Land" in card_types:
        reasons.append("land")
    if "tutor" in otags or re.search(r"search your library", oracle_text, re.IGNORECASE):
        reasons.append("tutor/library-search")
    if "land-destruction" in otags:
        reasons.append("land-destruction")
    if any(t in otags for t in ("ramp", "mana-dork", "mana-rock")):
        reasons.append("mana-ramp")
    return (len(reasons) == 0), reasons


def build_card_record(
    card: dict[str, Any],
    set_code: str,
    rulings: list[dict[str, str]],
    otags: list[str],
    existing: dict[str, Any] | None = None,
) -> dict[str, Any]:
    type_line = card.get("type_line", "")
    supertypes, card_types, creature_types = parse_type_info(type_line)
    oracle_text = extract_oracle_text(card)
    created_tokens, token_creature_types = extract_created_tokens(card)
    sorted_otags = sorted(set(otags))

    # Power / toughness (handle DFCs by taking front face if top-level missing)
    power = card.get("power")
    toughness = card.get("toughness")
    loyalty = card.get("loyalty")
    mana_cost = card.get("mana_cost")
    if mana_cost is None and card.get("card_faces"):
        mana_cost = " // ".join(f.get("mana_cost", "") for f in card["card_faces"] if f.get("mana_cost"))
    if power is None and card.get("card_faces"):
        power = card["card_faces"][0].get("power")
        toughness = card["card_faces"][0].get("toughness")
        loyalty = card["card_faces"][0].get("loyalty")

    rarity = card.get("rarity", "")
    pauper_legal = card.get("legalities", {}).get("pauper") == "legal"
    artisan_legal = rarity in ("common", "uncommon")
    bb_eligible, bb_flags = check_battle_box_eligible(card_types, sorted_otags, oracle_text)

    # Preserve Layer 2, Layer 3, and 17Lands telemetry non-destructively
    layer2_notes = existing.get("layer2_notes", []) if existing else []
    interactions = existing.get("interactions", []) if existing else []
    layer3_verdict = existing.get("layer3_verdict", "[Pending Data Audit]") if existing else "[Pending Data Audit]"
    telemetry = existing.get("telemetry", None) if existing else None
    grades = existing.get("grades", None) if existing else None

    return {
        "oracle_id": card["oracle_id"],
        "scryfall_id": card["id"],
        "set_code": set_code.lower(),
        "collector_number": card["collector_number"],
        "name": card["name"],
        "mana_cost": mana_cost or "",
        "cmc": card.get("cmc", 0),
        "colors": card.get("colors") if card.get("colors") is not None else [],
        "color_identity": card.get("color_identity", []),
        "color_bucket": parse_color_bucket(card),
        "type_line": type_line,
        "supertypes": supertypes,
        "card_types": card_types,
        "creature_types": creature_types,
        "is_legendary": "Legendary" in supertypes,
        "is_vehicle": "Vehicle" in type_line,
        "is_mount": "Mount" in type_line,
        "oracle_text": oracle_text,
        "power": power,
        "toughness": toughness,
        "loyalty": loyalty,
        "rarity": rarity,
        "keywords": card.get("keywords", []),
        "created_tokens": created_tokens,
        "token_creature_types": token_creature_types,
        "otags": sorted_otags,
        "rulings": rulings,
        "pauper_legal": pauper_legal,
        "artisan_legal": artisan_legal,
        "battle_box_eligible": bb_eligible,
        "battle_box_flags": bb_flags,
        "image_uri": extract_image_uri(card),
        "scryfall_uri": card.get("scryfall_uri", ""),
        # Layer 1.5: 17Lands Telemetry (populated by engine/merge_telemetry.py)
        "telemetry": telemetry,
        "grades": grades,
        # Layer 2: Tagged Hypotheses (preserved across Layer 1 refreshes)
        "layer2_notes": layer2_notes,
        "interactions": interactions,
        # Layer 3: Audited Verdict (preserved across Layer 1 refreshes)
        "layer3_verdict": layer3_verdict,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest a paper booster-legal MTG set from Scryfall.")
    parser.add_argument("--set", dest="set_code", default="dft", help="3-letter MTG set code (default: dft)")
    args = parser.parse_args()

    set_code = args.set_code.lower()
    repo_root = Path(__file__).resolve().parent.parent
    out_dir = repo_root / "sets" / set_code
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "cards.json"
    cache_dir = repo_root / ".cache" / "scryfall_bulk"

    # Load existing records for non-destructive merge
    existing_by_oracle: dict[str, dict[str, Any]] = {}
    if out_file.exists():
        with open(out_file, "r", encoding="utf-8") as f:
            prev = json.load(f)
        for rec in prev.get("cards", []):
            if rec.get("oracle_id"):
                existing_by_oracle[rec["oracle_id"]] = rec
        print(f"Loaded {len(existing_by_oracle)} existing records for non-destructive merge.")

    # Fetch set metadata
    set_meta = scryfall_get(f"{SCRYFALL_API}/sets/{set_code}") or {}
    set_name = set_meta.get("name", set_code.upper())
    released_at = set_meta.get("released_at", "")

    # Fetch booster-legal non-basic non-digital cards
    base_query = f"e:{set_code} is:booster -t:basic -is:digital"
    print(f"Fetching Scryfall cards for query: `{base_query}` ...")
    raw_cards = fetch_search_all(base_query)
    print(f"Fetched {len(raw_cards)} cards for {set_name} ({set_code.upper()}).")

    # Guardrail: verify zero digital/Alchemy cards
    digital_cards = [c["name"] for c in raw_cards if c.get("digital") or c.get("set", "").startswith("y")]
    if digital_cards:
        raise RuntimeError(f"Digital/Alchemy cards leaked into ingestion: {digital_cards}")

    target_oracle_ids = {c["oracle_id"] for c in raw_cards if c.get("oracle_id")}
    rulings_by_oracle = fetch_rulings_index(cache_dir, target_oracle_ids)
    otags_by_oracle = fetch_oracle_tags(set_code, base_query)

    # Sort by collector_number (numeric prefix then alpha)
    def cn_sort_key(c: dict[str, Any]) -> tuple[int, str]:
        cn = c.get("collector_number", "0")
        m = re.match(r"^(\d+)(.*)$", cn)
        return (int(m.group(1)), m.group(2)) if m else (999999, cn)

    raw_cards.sort(key=cn_sort_key)

    records = []
    for c in raw_cards:
        oid = c["oracle_id"]
        rec = build_card_record(
            card=c,
            set_code=set_code,
            rulings=rulings_by_oracle.get(oid, []),
            otags=otags_by_oracle.get(oid, []),
            existing=existing_by_oracle.get(oid),
        )
        records.append(rec)

    payload = {
        "schema_version": "1.0",
        "set_code": set_code,
        "set_name": set_name,
        "released_at": released_at,
        "query": base_query,
        "card_count": len(records),
        "ingested_at": datetime.now(timezone.utc).isoformat(),
        "cards": records,
    }

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print(f"Wrote {len(records)} canonical Layer 1 card records to {out_file}")


if __name__ == "__main__":
    main()
