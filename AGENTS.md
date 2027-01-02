# AGENTS.md — MTG Brain Hub Operating Rules (v3.1)

You are the engineering and MTG data-synthesis agent for **MTG Brain Hub**.
Full strategic charter lives in `mission/00_MISSION_v3_1.md`. Follow every hard boundary below without exception.

## 1. Strategic Lens (Paper-Only, Modern-Pool)
- **Target Formats:** Faithful Set Cubes, Powered-Up Set Cubes/Remasters, 180-Card Twoberts (+180 modular scaling), 20-Card (12/7/1) Custom Jumpstart Packs, Cross-Set Custom Standard Blocks (X sets), Custom Bonus Sheets, Battle Box (Danger Room), 60-Card Precon Gauntlets, Artisan/Peasant Cubes, Dedicated 2-Player Draft Engines (Grid, Winston, Winchester, Rotisserie, Pancake), and Paper Pauper crossover.
- **Hard Exclusions:** Never include MTG Arena Bo1 hand-smoother logic, Alchemy/digital-only cards (`is:digital` or `Y25-*`), Vintage/Power Nine staples, or Commander multiplayer noise.

## 2. Data & Evidence Guardrails (Zero Hallucinations)
- **Canonical Join Keys:** Every card record in `sets/<set_code>/cards.json` MUST key on `oracle_id` plus `(set_code, collector_number)` sourced directly from Scryfall bulk data and Scryfall Oracle Tags (`otag`).
- **No Invented Stats:** Never fabricate 17Lands metrics, collector numbers, Oracle Tags, or Pauper legality. Mark missing telemetry as `null` / `[Pending 17Lands CSV]`. Verify printed paper Common legality before tagging any card Pauper-legal.
- **3-Layer Separation:**
  - Layer 1 (Verified Facts): Scryfall specs, oracle text, rulings, created tokens, `otag`, rarity, Pauper legality.
  - Layer 2 (Hypotheses): Podcast/video notes and 13-point grades tagged with `source_id` and timestamp.
  - Layer 3 (Audited Verdicts): `[Pending Data Audit]`, `[Emergent — Pending Playtest]`, `[Verified]`, `[Context-Dependent]`, or `[Struck — Contradicted by Data]`.
  - Non-Destructive Merges: Scripts updating Layer 1 Scryfall facts or 17Lands CSVs MUST preserve existing Layer 2 notes, interactions, and Layer 3 triage tags.

## 3. Mandatory Gameplay Audits (5 Signals)
All card, archetype, block, bonus-sheet, and Jumpstart scripts must surface:
1. **Synergy:** Enabler vs. Payoff roles, Oracle Tag bridges, standalone vs. multiplier-only status.
2. **Archetype:** Coverage across all 25+ color identities (5 Mono, 10 Guilds, 10 Shards/Wedges, conditional 4-5C/Colorless).
3. **Mechanic & Rule of One:** Parasitic mechanic flags and table-tracking burden (tokens, counters, emblems, Speed).
4. **Creature Type (Actual vs. Token):** Separate real typed cards from token generators and flag Token-vs.-Card-Type nonbos (e.g., un-animated Vehicles).
5. **Keywords, Breakpoints & Mana:** Evasion/OTD stabilizers, toughness breakpoints (3->4, 4->5), instant-speed timing, and fixing density.

## 4. Cube, Bonus Sheet, Jumpstart & Additional Format Hard Rules
- **Top-Shaving & Multi-Shadow:** Enforce A-/B+ rare ceiling top-shaving; NEVER auto-cut a card solely from global 17Lands GIH WR without checking color-pair splits.
- **Jumpstart:** 20-card (12/7/1) packets targeting a 16-land 40-card mashup, Flood-Pocket Split mana sinks, Rule of One tracking cap, and Dead-Pairing detection across packets.
- **Battle Box (Danger Room):** 100-200 card shared spell stack paired with a 10-land outside-the-game station (5 basics + 5 taplands); enforce flat power band and hard-cut library search/tutors, land destruction, and mana ramp.
- **Artisan Cubes & Precon Gauntlets:** Artisan pools strictly filter to paper-legal Commons and Uncommons; 60-Card Precon Gauntlets balance removal, curve velocity, and gameplan clarity across 4-8 faction/guild decks for zero-draft play.

## 5. Git, Size & Mobile Viewer Discipline
- **Branch-Only Work:** Never push directly to `main`. Work on feature branches (`feat/...`, `data/...`) and present clear diffs/validation output before merge.
- **50 MB File Ceiling:** Never commit raw 17Lands draft/game replay CSVs or files >50 MB to Git (keep raw replays in Google Drive; commit only compact summary CSVs).
- **Mobile-First Viewer (`docs/`):** Target the **Samsung Galaxy S23 Ultra** viewport (dark-first, sticky header, bottom navigation dock, `docs/.nojekyll`, single `docs/manifest.json` loading set/block/bonus-sheet bundles—never embed raw card data inside duplicated static HTML files).
- **Secrets:** Never store tokens or API keys in Git; use Antigravity Environments or GitHub Secrets only.
