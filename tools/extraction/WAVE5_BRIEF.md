# Addendum for this wave (Chapter Approved annuals)

Read `/home/claude/bok/AGENT_BRIEF.md` and then `/home/claude/bok/WAVE4_BRIEF.md` first;
everything there applies except where this addendum says otherwise.

A Chapter Approved annual is a compilation of magazine articles: complete army lists,
variant lists that modify a codex, single units and characters, Q&A, codex updates,
missions, design-your-own rules and essays. Your job has three parts, in this order.

1. **Index the whole book.** Write `/home/claude/bok/bok/reference/<slug>/index.yaml`:
   one entry per article with `title`, `pdf_pages`, `printed_pages`, `kind`
   (army-list | variant-list | units | characters | qa | codex-update | missions |
   design-rules | trial-rules | essay | hobby), `armies` and `status`
   (extracted -> where | not-extracted -> one line why). Do this from the OCR text and
   a look at the page images where the OCR is poor.
2. **Extract every army list and variant list** named in your assignment, one folder
   per list under `/home/claude/bok/bok/factions/<id>/`, validated before you start the next.
   A variant that modifies a codex is a supplement: set `parent:` to the list named in
   your assignment and use `inherits` / `changes` entries as in
   `/home/claude/bok/bok/factions/steel-legion/` and `/home/claude/bok/bok/factions/black-templars/`.
   `faction.yaml` carries `family` and `source_label` as given.
3. **Single units, characters, missions and codex updates** go into
   `/home/claude/bok/bok/reference/<slug>/additions.yaml` as a list `additions:`; each entry
   has `id`, `kind` (unit | character | wargear | psychic | mission | codex-update),
   `for_list` (the BOK list it belongs to, or `any`), `page`, and then the same fields a
   unit, item or rule would have in a faction folder. Codex updates are recorded as
   `changes:` statements (what the book says changes, with the numbers); do NOT edit the
   existing faction folders yourself. Q&A sections: index only, unless your assignment says otherwise.

Rules of this wave:
- Numbers come only from rendered page images. Summarise rules in your own words.
- Skip (index only): trial assault and vehicle rules (superseded by the 4th edition
  rulebook), vehicle design rules, creature design rules, tactics articles, painting,
  letters, club lists.
- If a list in your book reprints one that another list in the BOK already holds
  (your assignment names the likely ones), compare profiles, points and rules page by
  page. Identical: say so in the index and do not create a folder. Different: create
  your folder and add `differences_from: {list: <id>, items: [...]}` to its `faction.yaml`.
- Do not write `title:` lines on units and do not edit `lists.yaml`.
- Do not touch `/home/claude/bok/bok/factions/dark-angels/` or anything about Dark Angels
  or the Ravenwing; index those pages as `codex-update, handled centrally`.
- Do not use any memory tools. Nothing in this task should be saved to memory.
- Run `python3 -I /home/claude/bok/scripts/check_factions.py` and fix everything it
  reports for your folders. Touch nothing outside your faction folders, your reference
  folder and your tmp folder `/home/claude/bok/tmp/<slug>/`.
- Work in priority order and write files as you go, so that finished lists survive if
  you run out of time. Final report: at most 500 words: folders created (units per
  list), what went to additions.yaml, what is index-only, every unclear value, every
  page you could not read.
