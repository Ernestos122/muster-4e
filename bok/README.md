# Warhammer 40,000 4th edition BOK

Body of knowledge for converting modern datasheets and army rules to 4th edition
(baseline: the game as it stood at launch in 2004).

## Layout

| Path | What it is |
|---|---|
| `PLAN.md`, `plan.yaml` | Progress and resume instructions (`plan.yaml` is the source of truth) |
| `MISSING.md`, `missing.yaml` | Missing pages and books, placeholders, judgement calls to confirm |
| `sources.yaml` | Every source book: role, page count, text-extraction status |
| `rules/*.yaml` | Core rules, one file per rulebook chapter (canonical data) |
| `core-rules-reference.md` | Readable version, generated from `rules/*.yaml` |
| `game-variants.md` | Combat Patrol, Kill-team, the Special/Battle/Raid/Breakthrough missions and Campaigns, generated from `rules/combat-patrol.yaml`, `kill-team.yaml`, `special-missions.yaml`, `campaigns.yaml` |
| `learn-to-play.md` | The game in the order it is played: setting up, one full turn step by step, ending the game, and a worked exchange. Generated from `guide/learn-to-play.yaml` by `tools/render_guide.py`, which checks every rule link and the example profiles |
| `schema/army-list.md` | Data model for army lists and the option model the builder validates |
| `factions/<list>/` | One army list per source book, as data, plus a generated readable page |
| `lists.yaml`, `versions.yaml` | Which lists belong to the same army, and which units exist in more than one list |
| `reference/rulebook-3e/` | 3rd edition rulebook weapon, armour and vehicle tables (for profiles the codexes do not print) |
| `reference/chapter-approved-2002/`, `-2003/`, `-2004/` | For each annual: `index.yaml` (every article and where it went) and `additions.yaml` (single units, characters, missions and codex corrections that belong to other lists) |
| `crosscheck/` | Comparison of each period list with outside data; differences and how the scan settled them |
| `modern/` | 11th edition datasheets used as conversion input (numbers and one-line ability notes) |
| `conversion/` | Unit skeleton: guidelines, chassis and shell tables for adapted and custom units |
| `../tools/` | Validators and generators |

Still to come: the rest of `conversion/` (the conversion guide) and
`converted/<army>/` (modern units in 4th edition form).

## Versions

Every source book is its own list. Where the same unit is printed in more than
one book of an army (for example a Tactical Squad in the 3rd and 4th edition
Space Marines codexes), each entry keeps its own profile and options and has a
`title` that names the source: "Tactical Squad (Codex Space Marines 3rd ed.)".
`versions.yaml` lists every such unit; `tools/versions.py` regenerates the
titles after a new list is added to `lists.yaml`.

## Rule entry schema

```yaml
- id: shooting.instant-death     # stable, <chapter>.<slug>; used for links and by the site
  title: Instant Death
  page: 27                        # printed page in the rulebook
  summary: One sentence that states the rule.
  points: [ ... ]                 # extra conditions and exceptions, one per line
  table: {columns: [...], rows: [[...]]}   # optional
  formula: [{when: ..., need: ...}]        # optional, for charts that reduce to a rule
  example: {name: ..., range: ..., S: ..., AP: ..., type: ...}  # weapon anchors
  see_also: [other.rule-id]
```

Rules are summarised in plain words, not transcribed; `page` points to the full
wording in the printed book.

## How it was checked

- Rule text was drafted from OCR of the scan.
- Every numeric chart was read from the page image, not from OCR: the Damage
  Chart (all 100 cells), close combat To Hit chart, cover table, vehicle
  moving-and-shooting table, the three vehicle damage tables, assault-vs-vehicle
  to-hit table, grenade penetration table, mission table and Strategy Ratings.
- Tables taken from OCR text only (they are printed as sentences and read
  cleanly): passenger damage, scoring units and Victory Points, Reserves,
  outnumbering modifiers, margin of victory.
- All `see_also` links resolve (`tools/check_rules.py`).
- The Universal Special Rules stars ("lost when mixed") were legible on six
  rules; a star the scan dropped would be missing here.

## Plan and progress

`plan.yaml` is the source of truth for what is done and what is next; `PLAN.md`
is the readable view. To resume in a new session, follow the `resume` steps in
`plan.yaml`.

## Factions

`factions/<id>/` holds one army list as data (see `schema/army-list.md`) plus a
generated readable page (`<id>.md`). `tools/check_factions.py` validates every
item, rule and transport reference.

## Scripts

The validators, page generators and plan tools live in `../tools/` and find the
BOK relative to their own location; `sh tools/build.sh` runs the checks and
rebuilds everything generated.

## Missing data

`MISSING.md` lists everything the BOK lacks or holds provisionally: missing scan
pages and books, placeholder entries and judgement calls. It is generated from
`missing.yaml` and the `placeholder` / `unclear` markers in the data.

## Conversion

`conversion/unit-skeleton.md` is the guideline for building adapted and custom
units (chassis class, shell, loadout, rules, price range).
