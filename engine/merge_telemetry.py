#!/usr/bin/env python3
"""
MTG Brain Hub — Non-Destructive 17Lands Telemetry Merger (engine/merge_telemetry.py)

Merges compact 17Lands summary CSV (`sets/<set_code>/17lands_summary.csv` or `--csv <path>`)
into `sets/<set_code>/cards.json` without overwriting any Layer 2 notes, interactions,
or Layer 3 audit verdicts.
"""

from __future__ import annotations

import argparse
import csv
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def parse_float(val: str | None) -> float | None:
    if val is None:
        return None
    s = val.strip().replace("%", "").replace("pp", "").replace(",", "")
    if not s or s in ("-", "N/A", "null", "None"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def parse_int(val: str | None) -> int | None:
    if val is None:
        return None
    s = val.strip().replace(",", "")
    if not s or s in ("-", "N/A", "null", "None"):
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def normalize_name(name: str) -> str:
    return " ".join(name.strip().lower().split())


def load_17lands_csv(csv_path: Path) -> dict[str, dict[str, Any]]:
    """Load 17Lands Card Ratings CSV (handles UTF-8 BOM) keyed by normalized card name."""
    by_name: dict[str, dict[str, Any]] = {}
    with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_name = (row.get("Name") or "").strip()
            if not raw_name:
                continue
            metrics = {
                "seen": parse_int(row.get("# Seen")),
                "alsa": parse_float(row.get("ALSA")),
                "picked": parse_int(row.get("# Picked")),
                "ata": parse_float(row.get("ATA")),
                "gp": parse_int(row.get("# GP")),
                "gp_pct": parse_float(row.get("% GP")),
                "gp_wr": parse_float(row.get("GP WR")),
                "oh": parse_int(row.get("# OH")),
                "oh_wr": parse_float(row.get("OH WR")),
                "gd": parse_int(row.get("# GD")),
                "gd_wr": parse_float(row.get("GD WR")),
                "gih": parse_int(row.get("# GIH")),
                "gih_wr": parse_float(row.get("GIH WR")),
                "gns": parse_int(row.get("# GNS")),
                "gns_wr": parse_float(row.get("GNS WR")),
                "iwd": parse_float(row.get("IIH") or row.get("IWD")),
            }
            by_name[normalize_name(raw_name)] = metrics
    return by_name


def main() -> None:
    parser = argparse.ArgumentParser(description="Non-destructively merge 17Lands CSV into cards.json.")
    parser.add_argument("--set", dest="set_code", default="dft", help="3-letter MTG set code (default: dft)")
    parser.add_argument("--csv", dest="csv_path", default=None, help="Optional source CSV path to copy & merge")
    args = parser.parse_args()

    set_code = args.set_code.lower()
    repo_root = Path(__file__).resolve().parent.parent
    set_dir = repo_root / "sets" / set_code
    cards_file = set_dir / "cards.json"
    summary_csv = set_dir / "17lands_summary.csv"

    if args.csv_path:
        src = Path(args.csv_path).resolve()
        if src != summary_csv.resolve():
            set_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, summary_csv)
            print(f"Copied {src} -> {summary_csv}")

    if not summary_csv.exists():
        raise FileNotFoundError(f"17Lands summary CSV not found at {summary_csv}")
    if not cards_file.exists():
        raise FileNotFoundError(f"Canonical cards.json not found at {cards_file}. Run engine/ingest_set.py first.")

    telemetry_by_name = load_17lands_csv(summary_csv)
    print(f"Loaded {len(telemetry_by_name)} rows from {summary_csv}")

    with open(cards_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    matched = 0
    unmatched: list[str] = []
    for card in data.get("cards", []):
        name_key = normalize_name(card["name"])
        metrics = telemetry_by_name.get(name_key)
        # Fallback for split/DFC cards where 17Lands uses front-face name
        if metrics is None and "//" in card["name"]:
            front_key = normalize_name(card["name"].split("//")[0])
            metrics = telemetry_by_name.get(front_key)

        if metrics is not None:
            card["telemetry"] = metrics
            matched += 1
        else:
            # Never fabricate stats; leave null if absent
            card["telemetry"] = card.get("telemetry", None)
            unmatched.append(card["name"])

    data["telemetry_merged_at"] = datetime.now(timezone.utc).isoformat()
    data["telemetry_matched_count"] = matched

    with open(cards_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Merged 17Lands telemetry for {matched}/{len(data.get('cards', []))} cards in {cards_file}.")
    if unmatched:
        print(f"Unmatched cards ({len(unmatched)}): {', '.join(unmatched[:10])}")


if __name__ == "__main__":
    main()
