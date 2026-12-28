# Modern (11th edition) inputs for conversion

Source decision (2026-12-22): unit datasheets and points are read from Wahapedia's
11th edition pages (`wahapedia.ru/wh40k11ed/factions/<faction>/<Unit>`).
Detachments, stratagems and enhancements come from the official Faction Packs on
Warhammer Community (free PDFs), which do not contain the full datasheets.

Since 2026-12-28 the whole 11th edition data export (20 tables, every datasheet,
points, ability and stratagem) is downloaded at once with `python3 tools/modern_fit.py
fetch` into `cache/wahapedia-11e/`, which is not committed. `modern_fit.py match` pairs
each datasheet with period units of the same name, and `fit` prints the crosstabs the
tables in `bok/conversion/` were chosen from. The files below are the first hand-made
anchors and are kept as worked examples.

What is stored here: numbers (statlines, weapon profiles, points, unit sizes),
option structure, and a one-line note per ability in our own words. Rule text is
not copied; the conversion only needs what a rule does, to pick the 4th edition
idiom for it.

Each file records `source_url` and `retrieved`. Points change with every balance
update, so they are a snapshot; conversion uses them only as a relative guide.

Format: one unit per file, `modern/<faction>/<unit>.yaml`.
- `stats`: M, T, Sv, W, Ld, OC, Inv
- `ranged` / `melee`: [name, range, A, skill, S, AP, D, keywords]
- `composition`, `points`, `options`, `abilities`, `keywords`, `period_match`
  (id of the same unit in a period list, if one exists: per the project rule that
  unit keeps its period profile and is used here only as a conversion anchor).
