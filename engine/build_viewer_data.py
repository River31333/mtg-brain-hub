#!/usr/bin/env python3
"""
MTG Brain Hub — Mobile Viewer Data Compiler (engine/build_viewer_data.py)

Compiles `sets/<set_code>/cards.json` into compact `docs/data/<set_code>.json`
and updates `docs/manifest.json` so `docs/index.html` loads all sets dynamically
without embedding raw card data inside duplicated static HTML files.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def compile_set_bundle(cards_json: Path, out_file: Path) -> dict[str, Any]:
    with open(cards_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    cards = data.get("cards", [])
    all_creature_types: set[str] = set()
    all_token_types: set[str] = set()
    all_keywords: set[str] = set()
    all_otags: set[str] = set()

    compact_cards = []
    for c in cards:
        for ct in c.get("creature_types", []):
            all_creature_types.add(ct)
        for tt in c.get("token_creature_types", []):
            all_token_types.add(tt)
        for kw in c.get("keywords", []):
            all_keywords.add(kw)
        for ot in c.get("otags", []):
            all_otags.add(ot)

        compact_cards.append(
            {
                "oracle_id": c["oracle_id"],
                "collector_number": c["collector_number"],
                "name": c["name"],
                "mana_cost": c.get("mana_cost", ""),
                "cmc": c.get("cmc", 0),
                "colors": c.get("colors", []),
                "color_identity": c.get("color_identity", []),
                "color_bucket": c.get("color_bucket", "Colorless"),
                "type_line": c.get("type_line", ""),
                "card_types": c.get("card_types", []),
                "creature_types": c.get("creature_types", []),
                "token_creature_types": c.get("token_creature_types", []),
                "created_tokens": c.get("created_tokens", []),
                "is_legendary": c.get("is_legendary", False),
                "is_vehicle": c.get("is_vehicle", False),
                "is_mount": c.get("is_mount", False),
                "oracle_text": c.get("oracle_text", ""),
                "power": c.get("power"),
                "toughness": c.get("toughness"),
                "loyalty": c.get("loyalty"),
                "rarity": c.get("rarity", ""),
                "keywords": c.get("keywords", []),
                "otags": c.get("otags", []),
                "rulings": c.get("rulings", []),
                "pauper_legal": c.get("pauper_legal", False),
                "artisan_legal": c.get("artisan_legal", False),
                "battle_box_eligible": c.get("battle_box_eligible", False),
                "battle_box_flags": c.get("battle_box_flags", []),
                "image_uri": c.get("image_uri"),
                "scryfall_uri": c.get("scryfall_uri", ""),
                "telemetry": c.get("telemetry"),
                "grades": c.get("grades"),
                "layer2_notes": c.get("layer2_notes", []),
                "layer3_verdict": c.get("layer3_verdict", "[Pending Data Audit]"),
            }
        )

    bundle = {
        "set_code": data["set_code"],
        "set_name": data["set_name"],
        "released_at": data.get("released_at", ""),
        "card_count": len(compact_cards),
        "compiled_at": datetime.now(timezone.utc).isoformat(),
        "facets": {
            "creature_types": sorted(all_creature_types),
            "token_creature_types": sorted(all_token_types),
            "keywords": sorted(all_keywords),
            "otags": sorted(all_otags),
        },
        "cards": compact_cards,
    }

    out_file.parent.mkdir(parents=True, exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(bundle, f, separators=(",", ":"), ensure_ascii=False)

    return {
        "set_code": bundle["set_code"],
        "set_name": bundle["set_name"],
        "released_at": bundle["released_at"],
        "card_count": bundle["card_count"],
        "data_path": f"data/{bundle['set_code']}.json",
        "compiled_at": bundle["compiled_at"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build docs/data/*.json and docs/manifest.json.")
    parser.add_argument("--set", dest="set_code", default=None, help="Optional single set code (default: all sets)")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    sets_dir = repo_root / "sets"
    docs_dir = repo_root / "docs"
    data_dir = docs_dir / "data"
    manifest_file = docs_dir / "manifest.json"

    set_entries = []
    for cards_json in sorted(sets_dir.glob("*/cards.json")):
        code = cards_json.parent.name.lower()
        if args.set_code and code != args.set_code.lower():
            continue
        out_file = data_dir / f"{code}.json"
        meta = compile_set_bundle(cards_json, out_file)
        set_entries.append(meta)
        size_kb = out_file.stat().st_size / 1024
        print(f"Compiled {meta['set_name']} ({code.upper()}): {meta['card_count']} cards -> {out_file} ({size_kb:.1f} KB)")

    manifest = {
        "schema_version": "1.0",
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "sets": set_entries,
        "blocks": [],
        "bonus_sheets": [],
    }

    with open(manifest_file, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"Updated {manifest_file} with {len(set_entries)} set(s).")


if __name__ == "__main__":
    main()
