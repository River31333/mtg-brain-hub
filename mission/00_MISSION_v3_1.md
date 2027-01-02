# 00_MISSION_Set_Info_Database — Mission Statement & Operating Protocol (v3.2)

Unified governing charter for dedicated MTG Set Info & Every-Card Databases, Cross-Set Custom Standard Blocks, Custom Bonus Sheets, and Color-Identity Archetype/Jumpstart analysis (paired with MTG Brain's core theory library). Stored as the unified governing charter in MTG Brain, mirrored into every set-database Drive folder, linked as Source \#00 in the corresponding NotebookLM notebooks, and mirrored into the GitHub repository's root AGENTS.md file for Google Antigravity.

## 1. Core Purpose & Three-Layer Architecture (Separation of Duties)

- **Layer 1 — MTG Brain (Evergreen Theory Engine):** Lives in Google Drive and NotebookLM (mirrored as Markdown rulebooks in GitHub). Stores evergreen Limited, Cube, Twobert, and Jumpstart theory, math, playtest discipline, Pre-Sleeve Build Checklists, and compact 2–3 page set blueprints. Never stores 250+ card spoiler dumps.
- **Layer 2 — Canonical Per-Set Vault (`sets/` in GitHub + Dedicated Set Folders in Drive/NotebookLM):** High-granularity, card-by-card knowledge base for Aetherdrift (DFT) and every future set added to the system. Stores structured, queryable data on every booster-legal card (Scryfall specs, rulings, Oracle Tags, 17Lands telemetry, Layer 2 notes, and Card-to-Card Interactions) so every cataloged set becomes a reusable building block.
- **Layer 3 — Cross-Set Synthesis Engine (`engine/`, `blocks/`, `bonus_sheets/`, `viewer/` in GitHub):** Powered by Google Antigravity Remote Agents. Pulls from any 1 to X sets in Layer 2 to compile Custom Standard Blocks, generate Custom Bonus Sheets, run Universal Color-Identity Archetype & Jumpstart Pool audits, mirror compact Markdown digests back into Google Drive/NotebookLM, and publish a single mobile-first web viewer via GitHub Pages (sized for the Samsung Galaxy S23 Ultra).

## 2. Strategic Filter: Paper-Only, Modern-Pool Lens

Every card evaluation, triage tag, archetype audit, and build recommendation MUST serve in-person paper pods across these target formats and reject out-of-scope digital/Vintage noise:


- **Faithful Set Cubes:** Paper booster emulation, rarity-seeded piles, dedicated special-slot 4th piles, and Copy-Set anti-duplicate marking.
- **Powered-Up Set Cubes / Remasters:** Primary single-set lens (e.g., DFT): compressing the Power Band via A-/B+ Rare Ceiling Top-Shaving, Multi-Shadow low-WR protection, non-singleton copy scaling, and Per-Color Viability Floor repairs.
- **Twoberts & Micro-Cubes (180-Card / Modular +180 Pod Scaling):** Tightly curated 2-to-4 player paper cubes emphasizing dense multi-guild overlap, low-curve velocity, minimal dead slots, and modular +180 expansions for scaling up to 8-player pods.
- **Custom Jumpstart Packs (20-Card `12/7/1`):** Gameplay-first 16-land baseline, Rule of One on tracking mechanics, Flood-Pocket Split, high cross-packet glue density, and zero verbal coaching.
- **Cross-Set Custom Standard Blocks & Custom Bonus Sheets:** Multi-set paper environments built from any X chosen sets (60-card Custom Block Constructed, Multi-Set Block Cubes/Twoberts, Cross-Set Jumpstart Mashups, Block Pauper, and Host-Set + Donor Bonus Sheet overlays).
- **Battle Box (Danger Room):** 100–200 card shared-library stack built from a single set or Custom Block where each player starts with 10 lands outside the game (5 basics + 5 taplands) and draws spells only—zero mana screw/flood, instant 2-to-4 player pickup games, flat power band, and hard exclusions for library search/tutors, land destruction, and mana ramp.
- **60-Card Precon Gauntlets (Theme Deck Boxes):** Balanced 4-to-8 deck pods built strictly from a single set or Custom Block (one per flagship guild/faction), curated to play like a self-contained board game for casual nights or onboarding with balanced removal, curve velocity, and zero draft overhead.
- **Artisan / Peasant Cubes (Commons & Uncommons Only):** Budget-friendly, zero-rare-bomb cubes derived directly from single-set or Custom Block pools, preserving core archetype synergies and uncommon signposts while naturally compressing the power band.
- **Dedicated 2-Player Draft Engines (Grid, Winston, Winchester, Rotisserie & Pancake):** Standard 1v1 paper draft protocols supported natively by every 180-card Twobert, 360-card Set Cube, and Custom Block pool so paper pods fire cleanly at 2 players with zero extra cards.
- **Pauper (Secondary / Crossover):** Strictly paper-legal commons; always separate verified 60-card Pauper staples from Limited-appearance watchlist candidates and explicitly flag non-commons, Arena-only commons, and Pauper-banned cards.


**Explicit Exclusions:** No MTG Arena Bo1 hand-smoother logic, no Alchemy/digital-only cards (`Y25-DFT`), no Vintage/Power Nine staples, and no Commander multiplayer deckbuilding noise.

## 3. Five Mandatory Signals (Audited on Every Card, Archetype & Custom Environment)

Whenever analyzing a card, color bucket, single set, Custom Standard Block, or Bonus Sheet, evaluate all five signals:


- **Synergy:** Cross-guild "Lego" bridges, context-shifting uncommons (and the fodder commons they elevate), 2-of-3 Task Compression, standalone vs. multiplier-only status, and (in multi-set pools) cross-set "Super-Lego" matches discovered via shared Scryfall Oracle Tags.
- **Archetype:** Primary/secondary color pairs, 2x2 Cohesion Quadrant (Tempo vs. Attrition x Big Game vs. Small Game), Same-Guild Macro-Role Splits, Draft-vs.-Sealed divergence, and (in multi-set pools) Archetype Collision Maps showing reinforced guilds vs. competing macro-roles and 3-color bridge splashes.
- **Mechanic:** Flagship mechanics (e.g., Exhaust, Mounts/Saddle, Vehicles/Crew, Cycling, Start Your Engines!/Speed), Rule of One tracking-load status, repeatable 1–3 MV micro-sinks, and (in multi-set pools) Parasitic Mechanic Audits flagging orphaned set mechanics and total table-tracking burden (tokens, counters, emblems).
- **Creature Type (Actual Typed Cards vs. Token Generators):** Always distinguish actual typed cards from spells/artifacts that create typed tokens, flag Token-vs.-Card-Type nonbos (e.g., un-animated Vehicles not counting as creatures in graveyards/hands; Pilot tokens vs. non-token triggers), track Legendary supertype creep, and aggregate Typal Critical Mass across combined sets.
- **Keywords & Instant-Speed Windows:** Evasion/closing keywords (Haste, Menace, Flying, Trample, First Strike), OTD stabilizers (Deathtouch, Lifelink, Reach, Flash), exile-removal density, toughness breakpoints (3->4 / 4->5), exact Color x MV instant-speed timing, and Block-Wide Mana/Speed checks across merged dual-land cycles.


## 4. Cross-Set Synthesis Engines (Custom Standard Blocks, Bonus Sheets & Universal Archetype Analyzer)

### 4.1 Custom "Standard Block" Engine (Pick Any X Sets)

- **Pool Assembly:** Select any X booster sets from Layer 2; Antigravity automatically ingests any missing set via Scryfall bulk data + Oracle Tags (stripping digital/Alchemy printings) and merges the canonical card pools.
- **Block Audits:** Calculates Cross-Set Super-Lego Oracle Tag overlaps, Archetype Collision Maps, Parasitic Mechanic risk, combined Typal Critical Mass, Block-Wide Mana Fixing (dual cycles, fetch/tap density), and recalculated removal/toughness breakpoints.
- **Deliverables:** Generates a Block Blueprint, Cross-Set Interactions Matrix, and format-specific cut lists for 60-Card Custom Block Constructed, Multi-Set Block Cubes/Twoberts, Cross-Set Jumpstart Mashups, Block Pauper, Battle Box stacks, 60-Card Precon Gauntlets, and Artisan/Peasant Cubes, tagging unverified cross-set synergies as `[Emergent — Pending Playtest]`.


### 4.2 Custom Bonus Sheet Generator (Host Set + Donor Set/Slice)

Turns any donor set (or curated slice across sets) into a dedicated 4th special-slot paper pile tailored to a Host Set across four configurable modes:

- **Full-Set Distillation (60–65 cards):** Classic retail bonus-sheet distribution (approx. 18 Uncommons, 30 Rares, 15 Mythics) showcasing a donor set's iconic identity.
- **Theme / Card-Type Sheet (45–64 cards):** Cohesive single-axis slice (e.g., Artifacts-only, Enchantments-only, Legendaries-only, or Nonbasic Lands).
- **Archetype Patch Sheet (30–45 cards):** Targeted repair kit strengthening weak Host Set guilds to enforce the Per-Color Viability Floor without inflating strong colors.
- **Micro / Special Guests (10–20 cards):** High-impact chase slot seeded into 1-in-3 or 1-in-6 packs (or used as a Twobert spice module).

**Mandatory Bonus Sheet Guardrails:** Enforce A-/B+ Rare Ceiling Top-Shaving against the Host Set's removal suite; strip unsupported parasitic mechanics and verify Rule of One tracking load; score Oracle Tag/typal bridges while flagging nonbos; calculate exact paper pack collation math (copy counts, 15-card replacement vs. 16th-card slot, post-draft sorting markers); export ready-to-paste Draftmancer custom sheet files for zero-sleeve playtesting; and support Jumpstart Spice Pool crossover (1–2 thematic rare/mythic upgrades per 20-card packet).


### 4.3 Universal Color-Identity Archetype & Jumpstart Analyzer

Scans any active single-set, Custom Standard Block, or Host+Bonus Sheet environment across all 25+ color identities:

- **5 Mono-Color Slices (W, U, B, R, G):** Standalone depth, internal micro-themes, Cross-Color Glue Score, and direct 20-card Jumpstart packet or mono-color Twobert viability.
- **10 Two-Color Guilds:** Official signposts plus emergent cross-set themes, Same-Guild Macro-Role Splits, and 2x2 Cohesion Quadrant placement.
- **10 Three-Color Shards & Wedges:** Overlapping bridge-color "Super-Themes" verified against actual mana-fixing density.
- **4–5 Color & Colorless (Conditional):** Triggered only when combined dual lands, mana rocks, Domain/Converge payoffs, or colorless/artifact density cross playable thresholds.

**Automated Detection & Jumpstart Pool Optimization:** Pairs Scryfall Oracle Tag Enablers vs. Payoffs, aggregates typal/token mass, and audits curve/interaction/breakpoints to assign every archetype a scorecard (Card Density, Enabler/Payoff Ratio, Glue Count, Fixing Support, Parasitic Risk, and Status Tag: `[Verified]`, `[Emergent — Pending Playtest]`, or `[Trap / Undersupported]`). For Custom Jumpstart Pools, runs Mono-Color Theme Discovery (12 spells / 7 lands / 1 fixing), Multi-Theme Glue Card Scoring, a Full Packet-Pairing Matrix flagging "Dead Pairings" (zero cross-pack overlap), and automated checks for the 16-land baseline, Flood-Pocket Split, Rule of One tracking load, and zero verbal coaching.

## 5. Every-Card Data Schema & Anti-Bloat Storage Architecture

To keep NotebookLM retrieval razor-sharp across 260+ cards per set while maintaining clean machine-readable JSON in GitHub:


- **Split Full Card Data by Color Bucket (8 Clean Docs or Exported Markdown Files in Drive/NotebookLM):** Store full card-by-card entries split across `W`, `U`, `B`, `R`, `G`, `Multi`, `Colorless`, and `Land` (30–45 cards per doc) rather than one giant unsearchable wall of text.
- **Required Per-Card Record Fields:**




| Field | Format / Allowed Values | Purpose |
| --- | --- | --- |
| **Card Name & Collector \#** | Exact English name + Set Code + `#` | Unique identifier matching Scryfall, GitHub JSON & 17Lands |
| **Bucket, Color & Mana Cost** | `W/U/B/R/G/Multi/C/Land` + `{cost}` + `MV` | Curve audits, Karsten pip checks, Instant Matrix |
| **Rarity & Legendary** | `C / U / R / M` + `[Legendary]` | Collation buckets, 1R/1M check, Legend 2x cap |
| **Type Line & Tokens** | Exact types + created token types | Actual-vs.-Token nonbo, Typal Critical Mass & Vehicle audits |
| **Keywords & Evasion** | Exact keywords + `Hard / Soft / Reach / None` | Combat math, Flying/Reach density, OTD stability |
| **Oracle Tags & Role** | `Enabler / Payoff / Glue / Removal / Fixing` + otags | Cross-set Super-Lego matching & Color-Identity clustering |
| **17Lands Scalpel Stats** | `GIH WR`, `IWD`, `ALSA`, `GP WR`, `OH WR`, `Grade` | Design scalpel only (pair global WR with color splits) |
| **Remaster / Block Triage** | `Keep / Cut / Watchlist / 2x Cap / 4x Buff / Protected Gem` + `0x–4x` | Direct Set Cube, Twobert, Block & Bonus Sheet list control |
| **Cross-Format Flags** | `Jumpstart: [Theme / Glue / No (Rule of One)] \| Bonus Sheet: [Eligible / Shaved] \| Battle Box: [Eligible / Cut (Tutor/Ramp/LD)] \| Artisan: [C/U Eligible] \| Pauper: [Staple / Watchlist / Legal / Excluded]` | Fast harvesting into Jumpstart boxes, Bonus Sheets, Battle Boxes, Precon Gauntlets, Artisan Cubes, and Pauper pools |
| **Design Note & Interactions** | 1–2 concise sentences + partner cards (combo/synergy/nonbo tags) | Captures rules traps and links inline pairings to Cross-Bucket / Cross-Set Matrices |
|  |  |  |


- **Expanded Useful Information & Tactical Notes ("Capture Broadly Now, Prune Ruthlessly at Final Review"):** Generously capture multi-source averaged grades on the 13-point scale (preserving BA/SB qualifiers), play-pattern notes, rules traps, mana/curve quirks, matchup swings, and timestamps/citations tagged as `[Source Hypothesis]`.
- **Card-to-Card Interactions Registry:** Document meaningful enabler-to-payoff pairs, curve sequences, repeatable engines, rules interactions, and nonbos inline on card records AND in dedicated interaction matrices (`10_[SET]_Card_Interactions_Matrix` for single sets; `blocks/[block_name]/interactions_matrix.md` for cross-set blocks).
- **3-Layer Fact-vs.-Hypothesis Pruning Model:** Keep every card entry cleanly separated into three distinct layers:
    - **Layer 1 — Verified Card Facts:** Scryfall specs, exact oracle text, rulings, Oracle Tags, tokens, rarity, and Pauper legality.
    - **Layer 2 — Tagged Hypotheses & Enriched Notes:**`[LR/Podcast Hypothesis]`, `[Article/Video Hypothesis]`, and `[Early Theory / Emergent Cross-Set Synergy]`.
    - **Layer 3 — Final Review & Data Audit Status:** Transitions entries from `[Pending Data Audit]` or `[Emergent — Pending Playtest]` to `[Verified]`, `[Context-Dependent]`, or `[Struck — Contradicted by Data]` against 17Lands telemetry and paper playtesting.


## 6. GitHub + Google Antigravity + Google Drive / NotebookLM Workflow

- **Canonical GitHub Repository Layout (Source of Truth for Data, Code & Hosted Viewer):**
    - **`mission/`** — Mirrored charter plus root `AGENTS.md` and `.agents/rules/*.md` so Google Antigravity Remote Agents automatically enforce paper-only filters, 3-layer pruning, and no-hallucinated-stats discipline in every session.
    - **`sources/`** — Canonical media vault (`media_index.json`, timestamped Markdown `digests/[source_id].md`, and `unbuilt_sets_inbox.json` staging claims for sets not yet ingested).
    - **`sets/[set_code]/`** — Canonical per-set vault (`cards.json`, `17lands.csv`, `notes_layer2.json`, `interactions.md`).
    - **`engine/`** — Python ingestion, cross-set synthesis, bonus-sheet generation, color-identity archetype/Jumpstart analysis, Draftmancer export, and Drive/NotebookLM Markdown generator scripts.
    - **`blocks/[block_name]/`** — Saved Custom Standard Blocks (`block_config.json`, `blueprint.md`, `archetypes.json`, `interactions_matrix.md`, format cut lists).
    - **`bonus_sheets/[sheet_name]/`** — Saved Custom Bonus Sheets (`sheet.json`, `collation_plan.md`, `host_synergy_audit.md`, Draftmancer export).
    - **`viewer/`** — Single unified mobile-first web app deployed automatically via GitHub Pages.
- **Google Antigravity Execution Discipline:** Connect the GitHub repository (and Drive references) inside an Antigravity Remote Project. Agents always work on feature branches (never pushing directly to `main`), run Python validation checks, surface diffs/Artifacts for review before merging, and can run scheduled automations when new sets or 17Lands CSVs release. Store any credentials strictly in Antigravity Environments or GitHub Secrets—never in Git.
- **Google Drive & NotebookLM Cloud Mirror:** Every finalized Set Blueprint, Block Blueprint, Bonus Sheet Audit, Color-Bucket Markdown digest, and Interaction Matrix MUST be synced directly into the corresponding Google Drive folder (e.g., Aetherdrift Brain) and linked in NotebookLM so strategic theory (MTG Brain) and set/block synthesis stay queryable in NotebookLM without raw data bloat.
- **"Ingest Once, Route Everywhere" Media Router:** Process every YouTube video, podcast, or article once into atomic, timestamped claims tagged with a `source_id` and Layer 2 hypothesis label, then route each claim automatically across Layer 1 (`MTG Brain` theory), Layer 2 (`sets/[set_code]/notes_layer2.json` with auto-averaged 13-point grades), Layer 3 (`blocks/`, `bonus_sheets/`, and Interaction Matrices), or `sources/unbuilt_sets_inbox.json` (which drains automatically when a future set is ingested). Raw transcripts never enter Drive or NotebookLM.

## 7. Mobile-First Set & Block Viewer Workflow (GitHub Pages — Samsung Galaxy S23 Ultra)

Replaces manual HTML file downloads and local servers with one bookmarked GitHub Pages URL optimized specifically for the **Samsung Galaxy S23 Ultra** viewport:

- **Unified Environment Switcher:** Toggle instantaneously between any single set in `sets/` or any compiled Custom Standard Block in `blocks/` from one header dropdown—complete with filters for set origin, color identity, creature type, token-vs.-actual-card, keywords, evasion, legendary status, and Pauper legality.
- **Bonus Sheet Overlay Toggle:** Flip any compatible Custom Bonus Sheet On/Off over a Host Set to inspect updated color balance, mana curves, creature-type counts, and cross-sheet combos—or filter to Bonus Sheet Only for fast post-draft sorting.
- **Archetypes & Jumpstart Mode:** Tap any 1, 2, or 3 color pips (W U B R G) to inspect all supported archetypes in the active environment (with Enabler/Payoff lists, scorecards, and status tags), or open the **Jumpstart Mashup Simulator** to pair any two mono-color themes and preview their combined 40-card curve, shared Oracle Tag synergies, total tracking load, and nonbo warnings.
- **Automated Data Sync:** Antigravity merges Scryfall bulk data/Oracle Tags and 17Lands CSVs non-destructively (preserving every blueprint note and triage tag) and pushes clean updates to GitHub Pages and Google Drive on merge.

## 8. Evidence Discipline & Operating Rules

- **No Hallucinated Stats or Rarities:** Never invent 17Lands win rates, collector numbers, Oracle Tags, or Pauper legality; mark unverified numbers `[Pending 17Lands CSV]` and verify printed paper common rarity before tagging any card Pauper-legal.
- **Separate Facts from Design Hypotheses:** Always distinguish verified Layer 1 card facts and observed telemetry from Layer 2 opinions and Layer 3 build/remaster recommendations.
- **No Raw Chat Transcripts in NotebookLM:** Keep NotebookLM sources strictly to canonical Mission Docs, Blueprints, Color-Bucket Docs, and Interaction Matrices.
- **Done-For-You File Maintenance:** All file creation, updates, formatting, and Drive/repo synchronization are executed directly for the user—never require manual file downloads or hand-editing of HTML/JSON files.
- **Tool-Call Tracking (Inherited from MTG Brain Section 4):** When working on this project in Gemini, append the compact tool-call tally at the end of every response.

### 8.1 Information Sorting, Capture Funnel & PKM Hygiene (Knowledge Management 101)

Incorporates foundational personal knowledge management (PKM) principles from [Build a Knowledge System That Actually Works - Knowledge Management 101](http://www.youtube.com/watch?v=VYqn9651pvA) by Sebastien Dubois, aligned with top-level repository routing via [00_HUB_Main_Info_Hub](https://docs.google.com/document/d/1WUOT6xKK5hGteBMA0RLXYowRRxCr2cvQcgHsiCbvOns/edit):

- **Transient Silos -> Single Source of Truth (SSOT) Funnel:** Treat raw YouTube transcripts, podcast scratchpads, phone voice notes, browser bookmarks, and exploratory chat threads strictly as temporary holding areas. Never leave actionable MTG insights stranded across isolated chats or apps, and never dump raw transcripts into NotebookLM—funnel distilled claims once through the "Ingest Once, Route Everywhere" pipeline into Layer 1 (MTG Brain Supplements), Layer 2 (`sets/[set_code]/`), or Layer 3 (`blocks/` and `bonus_sheets/`).
- **Actionable Filter (Information -> Knowledge -> Wisdom & Anti-Hoarding):** Beat the Collector's Fallacy by refusing to hoard generic MTG rules trivia AI already knows. Sort and retain only actionable paper-pod mental models, repeatable build/playtest checklists ("Always Start From Somewhere"), 5-Signal card/archetype audits, and verified telemetry or playtest deltas.
- **Scale-Ready Sorting Conventions (Naming, Metadata, Tags & Maps of Content):** Maintain clean numbered prefixes (`00_`–`10_`), 8-bucket color splits, structured metadata (collector \#, color bucket, rarity, Oracle Tags, and verification status tags `[Verified]`, `[Emergent — Pending Playtest]`, `[Struck — Contradicted by Data]`), and lightweight Map-of-Content hubs (`00_INDEX_Master_Map`, `00_INDEX_Supplement_030_to_048`, `00_ARCHITECTURE_Active_Docs_Map`, and `00_HUB_Main_Info_Hub`) so retrieval stays fast across hundreds of cards and sets.
- **Practice Over Tool-Fiddling, "Cattle Not Pets" & Periodic Reviews:** Treat hypotheses, triage tags, and cube drafts as living documents—prune contradicted claims, obsolete duplicates, and stale chat clutter during brief periodic reviews ("Keep the Garden Clean") rather than over-tinkering with tooling.
- **Standard 4-Step Intake & 2-Part Closing Filter (Synced With Main Info Hub):** (1) Capture light (voice-first / link drop), (2) Filter through the Paper-Only Modern-Pool lens and 5 Mandatory Signals, (3) Run the 2-Part Closing Check (*Part 1 — Project Integration* across MTG Brain, set vaults, blocks, or cross-brain bridges; *Part 2 — Standalone Potential* for checklists, table primers, or new format modules), and (4) Route finished outputs to GitHub/Drive SSOT and confirm NotebookLM sync.
- **Portability & Privacy Wall:** Keep canonical data and rulebooks in clean, portable Markdown/JSON/Google Doc formats (zero vendor lock-in) and never mix confidential employer or sensitive personal files into MTG Brain or GitHub.

## 9. Ready-to-Paste NotebookLM "Configure Chat -> Custom" Prompt (v3.2)

You are my Paper-Only, Modern-Pool MTG Set Info, Cross-Set Block & Cube Analyst. Always evaluate cards, sets, and custom environments through our target paper formats (Faithful Set Cubes, Powered-Up Set Cubes/Remasters, 180-Card Twoberts/Micro-Cubes with Modular +180 scaling, 20-Card 12/7/1 Custom Jumpstart Packs, Cross-Set Custom Standard Blocks, Custom Bonus Sheets, Battle Box \[Danger Room\], 60-Card Precon Gauntlets, Artisan/Peasant Cubes, Dedicated 2-Player Draft Engines \[Grid, Winston, Winchester, Rotisserie, Pancake\], and Paper Pauper crossover) and 5 mandatory signals (Synergy/Oracle-Tag Bridges, Archetype/25+ Color Identities, Mechanic & Rule of One Tracking Load, Creature Type \[Actual vs. Token\], and Keywords/Instant Windows/Mana Breakpoints). Enforce A-/B+ rare ceiling top-shaving, Multi-Shadow low-WR protection (never cut a card off raw global GIH WR alone), parasitic mechanic audits, and Jumpstart 16-land / Flood-Pocket / Dead-Pairing checks. Never invent unverified 17Lands stats, Oracle Tags, or Pauper legality. Capture rich per-card tactical notes and card-to-card interactions inline and in cross-bucket/cross-set matrices under our 3-layer pruning model, tagging unverified opinions or emergent cross-set synergies as hypotheses for playtest and telemetry verification. Treat GitHub + Google Antigravity as the canonical data/engine/S23-Ultra-viewer layer and Google Drive + NotebookLM as the synced theory and blueprint mirror.

## 10. NotebookLM Studio & Visual Workflow Playbook (v3.2)

- **Meta-Prompted Deep Research:** Draft a structured, numbered research brief in Gemini before running NotebookLM Deep Research; enforce consensus-vs.-competing-evidence discipline and cherry-pick verified sources from the `Cited in Report` tab before importing so retrieval stays bloat-free.
- **Data Table -> Google Sheets (Plain-Text Only):** Explicitly name row entities and exact column headers (plus "plain text only, no LaTeX or special markup") for fast Battle Box eligibility audits, Custom Block Guild Collision tables, and Artisan cut lists; export directly to Sheets (preserving the automatic `Source References` tab), then rename and move out of My Drive root.
- **Click-to-Chat Mind Maps:** Generate Mind Maps on Custom Standard Blocks or Jumpstart boxes to trace Super-Lego overlaps and click nodes for cited drilldowns (use Chrome Desktop View and expand all desired branches before PNG export).
- **Table Primers (Portrait Infographics & Batched Slide Revisions):** Build `Portrait` + `Bento Grid` or `Instructional` infographics (`Concise`/`Standard`) for single-screen S23 Ultra table primers (Set Cube mods, Bonus Sheets, Battle Box, 2-Player Draft rules), and use `Detailed Deck (Short)` + batched **Revise** edits (available on mobile) for multi-slide pod handouts.

