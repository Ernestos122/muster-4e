# Army-list data schema (v1)

One folder per faction under `factions/<faction-id>/`. Period lists and converted
lists use the same schema, so the site and army builder read both the same way.

| File | Contents |
|---|---|
| `faction.yaml` | Source book, page offset, Strategy Rating, army-wide special rules |
| `armoury.yaml` | Armoury lists with points, plus the rules for using them |
| `wargear.yaml` | What each wargear item does (plain-words summary, page) |
| `weapons.yaml` | Ranged weapon profiles; close combat weapons link to core rules |
| `psychic.yaml` | Psychic powers |
| `units-*.yaml` | Unit entries, one file per Force Organisation slot |
| `traits.yaml`, `characters.yaml` | Army variants and special characters |

`page` is always the printed page number. Every number comes from the page image.

## Unit entry

```yaml
- id: tactical-squad            # stable id, unique in the faction
  name: Tactical Squad
  slot: Troops                  # HQ | Elites | Troops | Fast Attack | Heavy Support | Transport
  limit: "0-1"                  # optional; selections allowed per army
  page: 34
  unit_type: infantry           # infantry | jump-infantry | bike | jetbike | monstrous-creature | artillery | beasts-cavalry | vehicle
  profiles:                     # non-vehicle
    - {name: Space Marine, points: 15, WS: 4, BS: 4, S: 4, T: 4, W: 1, I: 4, A: 1, Ld: 8, Sv: "3+"}
  # vehicles instead use:
  # vehicle: {points: 50, front: 11, side: 11, rear: 10, BS: 4, type: [tank], transport: 10, fire_points: 1}
  # walkers add WS, S, I, A to `vehicle`.
  size: {min: 5, max: 10, text: "Sergeant and 4-9 Space Marines"}
  equipment: [bolter]           # what every model has before options
  options: [ ... ]              # see Option model
  rules: [usr.and-they-shall-know-no-fear, sm.combat-squads]   # ids of core or faction rules
  notes: [ ... ]                # plain-words restrictions the option model cannot express
  transport: [rhino, razorback] # dedicated transports this unit may buy
```

## Option model

Each option is one decision the builder offers. Fields:

| Field | Meaning |
|---|---|
| `id` | Unique within the unit |
| `kind` | `swap` (give up equipment for something), `add` (gain something), `upgrade` (a model becomes a named specialist), `armoury` (access to the armoury lists), `skill` (unit-wide ability), `transport` |
| `who` | Who may take it: `all` (every model, all or none), `any` (each model individually), `{models: N}` (up to N models), `{named: Sergeant}` |
| `gives_up` | Equipment removed (for `swap`) |
| `choices` | List of `{item, points}`; the model takes one |
| `points` / `points_per_model` | Cost when there is no choice list |
| `requires` / `excludes` | Conditions, e.g. `{size_max: 6}`, `{option: terminator-honours}`, `{without: transport}` |

Costs with two values in an armoury (`[25, 15]`) are for models with 2+ Wounds and
models with 1 Wound respectively.

## What the builder validates

1. Force Organisation chart (`rules/organising-a-battle.yaml`, `battle.force-organisation`).
2. `limit` on each unit and `size.min`/`size.max`.
3. Each option's `who`, `requires` and `excludes`.
4. Armoury rules in `armoury.yaml` (`rules:` block): weapon count, wargear points cap, no duplicates, restricted items.

## Points ranges (converted and custom units)

Period entries have one printed cost. Converted and custom units carry a range
and a default on each profile: `points_range: [min, max]` and `points: <default>`.
The builder uses `points` and shows the range.

## Placeholders

An entry whose value is missing carries `placeholder: true` and `needs: "<what
would fill it>"`. If a number is required to build a list, a provisional value is
given with `basis:` saying where it came from (`bok: ...` = copied from the same
item in another period list; `recalled ...` = from memory of a book not in the
library). `unclear: true` marks a judgement call where the book is ambiguous.
`scripts/missing_report.py` collects all of these into `MISSING.md`.

## Supplement lists

A supplement sets `parent: <faction-id>` in `faction.yaml` and a `list_changes`
block (`uses_parent_units`, `removes_parent_units`). Unchanged parent units need
no entry; modified ones are `{id, inherits: <parent unit id>, changes: {...}}`;
new units are full entries. `parent_mismatches` lists references that do not line
up with the parent list in the BOK.

A converted list may also set `also_uses: [<list-id>]`: the builder adds that list's own
units, weapons and items (not its parent's). The converted chapter lists use it to borrow the
converted Space Marine units (`space-marines-11c`) while sitting over their own period codex.

## Versions and titles

- `name` is the unit's printed name and stays the same across lists; `id` is stable within a list.
- `title` is generated (`scripts/versions.py`) for a unit that exists in more than one list of the same
  army: the name followed by the source in brackets. The site and the builder show `title` when it
  exists and `name` otherwise. Do not write it by hand.
- `epithet` is a special character's printed subtitle (rank or honorific). Optional flavour text.
- A supplement entry that only points at the parent codex (`inherits` with no `changes`) is not a
  separate version and gets no title.
