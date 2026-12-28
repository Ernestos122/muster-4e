# Working notes for coding agents

Read this before changing anything. It carries the decisions and conventions that
are not obvious from the code. `README.md` covers what the project is and how to
run it; `bok/README.md` covers the data model. `SESSION-LOG.md` is the history
of the owner's requests behind these decisions.

## What this is

A body of knowledge (BOK) for Warhammer 40,000 4th edition, extracted from scans of
3rd and 4th edition books, and a static app built on it. The end goal is to adapt
units and armies from newer editions (the current one is the 11th) to 4th edition
rules and play them.

## Where things stand

- `bok/plan.yaml` is the plan; `python3 tools/plan_status.py` prints progress and
  the next step, `python3 tools/plan_set.py <ID> done` marks one. 54 of 93 done.
- `bok/missing.yaml` lists gaps, placeholders and judgement calls.
- Done: core rules (280 summaries), 68 army lists, Combat Patrol, Kill-team,
  missions, campaigns, the learn-to-play guide, the app, and the Chapter Approved
  codex corrections (C35).
- Conversion tables fitted on units in both editions (D1-D6, `bok/conversion/`, `tools/modern_fit.py`).
  Primaris convert to T4 W1, Gravis to T4 W2 (owner decision, 2026-12-28).
- Owner direction for converted armies (2026-12-28): bring every current model into 4th edition.
  Borrow units, kit and rules from any list (`also_uses: [{list: [unit ids]}]`), fit each army's
  archetype, and create a special rule where nothing fits, rather than dropping a unit or option.
  An army with no period codex converts each unit on its nearest period archetype. Aircraft play as
  fast skimmers (as the 5th edition Stormraven). Primarchs are demigods: one fitted profile (WS 9 S 6 T 6
  W 3 A 7, 2+/3++) and points from their 11th edition ratio to 5 Intercessors (`tools/power_compare.py`).
  `python3 tools/coverage_modern.py` lists the current datasheets a converted list cannot field yet.
- Converted armies (E): `tools/convert_modern.py bok/conversion/armies/<army>.yaml` drafts
  `factions/<army>-11c/` over the period codex. Judgement calls go in the army file, not the
  draft; once reviewed the folder is the source. Space Marines, the five chapters, Grey Knights and Sisters converted (E01-E04,
  waiting for the owner's review; chapter lists borrow the converted units through `also_uses`). Not started: the guide with worked examples (D7).
- Extraction still open: Imperial Armour, Index Astartes, Cityfight, White Dwarf
  articles.
- A correction applied to a list is noted on the entry with the value the codex
  printed; `applied:` in `bok/reference/chapter-approved-*/additions.yaml` says
  where each one went.

## Rules that must hold

- **The YAML under `bok/` is the source.** `data/` and the `.md` pages in `bok/`
  are generated. Never edit them by hand; run `sh tools/build.sh`.
- **Print wins.** The books are the source for 3rd and 4th edition. Data from
  anywhere else never overrides a printed value. Wahapedia is used only for 11th
  edition datasheets.
- **Never invent a number.** Missing data gets `placeholder: true` and a `needs:`
  line, and an entry in `bok/missing.yaml`. A guess is `provisional: true` with a
  `basis:`. An editorial choice is `decision: true`. Unclear print is
  `unclear: true` with a `note`.
- **Every source book is its own list.** A unit that exists in several books is
  kept once per book; `tools/versions.py` writes the source-labelled `title`. Do
  not write `title` by hand.
- **Units with a period entry keep their printed profile.** Only units that never
  had one are converted.
- **Conversions are lenient.** Points are ranges, not exact values. A converted or
  custom unit has at most 4-5 special rules. See `bok/conversion/unit-skeleton.md`.
- **Stratagems:** no stratagem mechanic and no command points. A stratagem tied to
  one unit may become that unit's ability (at most one per unit, once per game or
  a paid upgrade, inside the special rules cap). A detachment may carry one the
  same way. Generic stratagems are dropped.
- **Checks must pass before a commit:** `python3 tools/check_rules.py` (no
  duplicate ids, no dangling links) and `python3 tools/check_factions.py` (`OK`).

## The app

- `index.html` and `app.js`, plain JavaScript, no framework, no bundler, no
  dependencies. Keep it that way: it has to open from a folder and host as it is.
- Data loads through script tags that call `MUSTER_DATA(name, value)`, not
  `fetch`, because browsers refuse to fetch local files.
- State lives in local storage under `muster-preview-v1`. A roster entry is built
  from model groups (`e.m = [{n, p, o, g}]`); options are either whole-unit or
  per-model (`modelLevel` in `app.js` decides).
- Lists with a `parent` are laid over the parent codex by `tools/build_data.py`
  (`inherit`). Change keys it does not apply end up in the unit's `not_applied`.
- Known gaps are listed in the README's Status section.

## Not in this repository

- The source scans, their OCR text and the collated PDFs. They are copyrighted and
  stay out (`.gitignore` blocks `*.pdf` and `text/`). More extraction needs the
  owner's scans on the local machine.
- `tools/extraction/` holds the scripts and briefs used for extraction so far, as
  reference. Their paths point at the original workspace and need adjusting.

## Extraction method, if more books are added

OCR is only for finding pages. Every number is read from the rendered page image,
never from OCR text. After extracting a list, compare at least one page against
the scan and note which pages were checked.
