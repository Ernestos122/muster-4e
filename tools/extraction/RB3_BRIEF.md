# Addendum: lists from the 3rd edition rulebook

Read `/home/claude/bok/AGENT_BRIEF.md` first; everything there applies except where
this addendum says otherwise.

- **Source PDF:** `/mnt/user-data/uploads/Warhammer_40_000_3rd_Edition_Rulebook_Complete.pdf`
  (292 pages, image-only scan at 150 dpi). Source slug: `core-rulebook-3e-complete`.
  OCR text for PDF pp. 160-292 is in `/home/claude/bok/text/core-rulebook-3e-complete/`.
- **Render** with `pdftoppm -jpeg -jpegopt quality=72 -r 105 -f P -l P -singlefile "<pdf>" /home/claude/bok/tmp/rb3-<army>/pP`
  (no `-cropbox` needed). Raise to `-r 150` plus a crop if a digit is unclear.
- **Exemplar:** `/home/claude/bok/bok/factions/space-marines-rb3/` and
  `/home/claude/bok/bok/factions/imperial-guard-rb3/` are two finished lists from this
  same book. Copy their layout, header comments and level of detail (they are simpler
  than the codex lists: no armoury section, a short character weapon list in
  `armoury.yaml`, a weapon summary in `weapons.yaml`, entry-level items in `wargear.yaml`).
- **Pages:** the scan is bound out of printed order, so the offset differs per list.
  Read the printed page number from the corner of each page; `page` in the data is the
  printed number. Put `source: {book: core-rulebook-3e-complete, pdf_page_offset: N}`
  and a `pages:` map in `faction.yaml`.
- **faction.yaml** must carry `family: <family>` and `source_label: "3rd ed. rulebook list"`.
- **Ids and names:** where a unit, weapon or item is the same thing as in the codex list
  of the same family already in the BOK (folder named in your assignment), reuse that
  folder's `id` and `name` spelling and keep the book's own heading in `printed_name`
  if it differs. The numbers and rules must still come from THIS book's pages.
- Each list has a summary page with all profiles and a weapon summary: cross-check
  every unit profile against it.
- Each list ends with an appendix of optional variants: summarise it as one
  `army_rules` entry with `points`, as the exemplars do.
- Do not write `title:` lines (a script adds them) and do not edit `lists.yaml`.
- Do not use any memory tools. Nothing in this task should be saved to memory.
- If you are given two or three lists, finish and validate one before starting the next,
  and report on each separately (the report limit is 400 words per list).
