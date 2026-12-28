# Addendum for this wave (supplements and small lists)

Read `/home/claude/bok/AGENT_BRIEF.md` first; everything there applies except where
this addendum says otherwise.

- **Finding your files:** `/home/claude/bok/scripts/manifest_all.tsv` maps each source
  slug to its PDF file name in `/mnt/user-data/uploads/`. OCR text per PDF page is in
  `/home/claude/bok/text/<slug>/pNNNN.txt` (good for finding things, not for numbers).
- **One folder per army list.** A book that holds several lists gets several folders,
  each with its own `faction.yaml`. Finish and validate one before starting the next.
- **faction.yaml** must carry `family: <family>` and `source_label: "<label>"` (both
  are given in your assignment) next to `id`, `name`, `kind: period`, `source`.
- **Parents.** The BOK now holds several printings of the main codexes. Your assignment
  names the parent list each supplement was written for; use that folder for
  `parent:`, for ids and for comparing costs. Finished supplement examples:
  `/home/claude/bok/bok/factions/blood-angels/` (parent space-marines) and
  `/home/claude/bok/bok/factions/craftworld-eldar/`.
- **Stand-alone small lists** (no parent) follow the normal full layout; where they
  borrow units or wargear from another army, reference that list's ids and say so in
  `notes`, and record how the book says the list may be used (own army, allies,
  opponent's consent) in `faction.yaml`.
- Special characters' printed subtitles go in `epithet:`. Do not write `title:` lines
  on units (a script generates them) and do not edit `lists.yaml`.
- Numbers come only from rendered page images. Summarise rules in your own words.
- Do not use any memory tools. Nothing in this task should be saved to memory.
- Run `python3 -I /home/claude/bok/scripts/check_factions.py` and fix everything it
  reports for your folders. Touch nothing outside your faction folders and your tmp
  folder `/home/claude/bok/tmp/<slug>/`.
- Final report: at most 350 words per list, in the format of the main brief.
