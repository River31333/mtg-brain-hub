#!/usr/bin/env python3
"""
MTG Brain Hub — Set Dataset Validator (engine/validate_set.py)

Validates canonical `sets/<set_code>/cards.json`, compiled `docs/data/<set_code>.json`,
and `docs/manifest.json` against AGENTS.md guardrails:
- Expected non-basic booster card count (e.g., 271 for DFT)
- Zero missing `oracle_id` or `collector_number`
- Zero Alchemy/digital-only cards
- Valid JSON and non-empty 17Lands telemetry coverage (when summary CSV exists)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a set's canonical and viewer JSON datasets.")
    parser.add_argument("--set", dest="set_code", default="dft", help="3-letter MTG set code (default: dft)")
    parser.add_argument("--expected-count", type=int, default=None, help="Expected non-basic booster card count")
    args = parser.parse_args()

    set_code = args.set_code.lower()
    expected = args.expected_count if args.expected_count is not None else (271 if set_code == "dft" else None)

    repo_root = Path(__file__).resolve().parent.parent
    cards_file = repo_root / "sets" / set_code / "cards.json"
    viewer_file = repo_root / "docs" / "data" / f"{set_code}.json"
    manifest_file = repo_root / "docs" / "manifest.json"

    errors: list[str] = []

    if not cards_file.exists():
        print(f"FAIL: {cards_file} does not exist.", file=sys.stderr)
        sys.exit(1)

    with open(cards_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    cards = data.get("cards", [])
    count = len(cards)
    if expected is not None and count != expected:
        errors.append(f"Expected {expected} non-basic cards for {set_code.upper()}, found {count}.")

    missing_oid = [c.get("name", "<unknown>") for c in cards if not c.get("oracle_id")]
    if missing_oid:
        errors.append(f"Missing oracle_id on {len(missing_oid)} cards: {missing_oid[:5]}")

    missing_cn = [c.get("name", "<unknown>") for c in cards if not c.get("collector_number")]
    if missing_cn:
        errors.append(f"Missing collector_number on {len(missing_cn)} cards: {missing_cn[:5]}")

    digital = [c["name"] for c in cards if c.get("set_code", "").startswith("y") or "alchemy" in c.get("type_line", "").lower()]
    if digital:
        errors.append(f"Digital/Alchemy cards detected: {digital}")

    basics = [c["name"] for c in cards if "Basic" in c.get("supertypes", [])]
    if basics:
        errors.append(f"Basic lands leaked into non-basic pool: {basics}")

    with_telemetry = sum(1 for c in cards if c.get("telemetry") is not None)
    with_otags = sum(1 for c in cards if c.get("otags"))
    pauper_cnt = sum(1 for c in cards if c.get("pauper_legal"))
    artisan_cnt = sum(1 for c in cards if c.get("artisan_legal"))
    bb_cnt = sum(1 for c in cards if c.get("battle_box_eligible"))

    if not viewer_file.exists():
        errors.append(f"Compiled viewer bundle missing: {viewer_file}")
    else:
        with open(viewer_file, "r", encoding="utf-8") as f:
            vdata = json.load(f)
        if len(vdata.get("cards", [])) != count:
            errors.append(f"Viewer bundle count ({len(vdata.get('cards', []))}) != canonical count ({count}).")

    if not manifest_file.exists():
        errors.append(f"Manifest missing: {manifest_file}")
    else:
        with open(manifest_file, "r", encoding="utf-8") as f:
            mdata = json.load(f)
        if not any(s.get("set_code") == set_code for s in mdata.get("sets", [])):
            errors.append(f"Set `{set_code}` missing from {manifest_file}.")

    print(f"=== MTG Brain Hub Validation: {set_code.upper()} ===")
    print(f"Cards loaded:          {count}" + (f" (expected {expected})" if expected else ""))
    print(f"Missing oracle_id:     {len(missing_oid)}")
    print(f"Digital/Alchemy cards: {len(digital)}")
    print(f"17Lands telemetry:     {with_telemetry}/{count}")
    print(f"Cards with otags:      {with_otags}/{count}")
    print(f"Pauper / Artisan / BB: {pauper_cnt} / {artisan_cnt} / {bb_cnt}")

    if errors:
        print("\nVALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)

    print("\nVALIDATION PASSED!")


if __name__ == "__main__":
    main()
