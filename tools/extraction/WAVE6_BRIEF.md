# Addendum for this wave (4th edition codexes, 2005-2008)

Read `/home/claude/bok/AGENT_BRIEF.md` and then `/home/claude/bok/WAVE4_BRIEF.md` first;
everything there applies except where this addendum says otherwise.

You are extracting one complete codex of the 4th edition era into its own list folder
`/home/claude/bok/bok/factions/<id>/`. It is a stand-alone list (no `parent:`) unless the
book itself tells the reader to use another codex for some entries; in that case say so in
`faction.yaml` and reference that list's ids in `notes`, as the brief describes.

- **Finished examples of 4th edition codexes** to copy for layout and style:
  `/home/claude/bok/bok/factions/eldar-4e/`, `/home/claude/bok/bok/factions/tau-empire/`,
  `/home/claude/bok/bok/factions/space-marines/`.
- **Entry format.** The later codexes (2007-2008) print each unit twice: a description page
  with profile, special rules and wargear in the "forces" section, and a compact army-list
  entry with points and options at the back. Use both: profiles, rules and wargear from the
  description pages, points, unit composition and options from the army list. Cross-check
  every profile against the summary/reference page at the end if the scan has one.
  Where a squad is priced as a whole ("5 models for 90 points, up to 5 more for +16 each"),
  record it that way (`squad_points`, `size`, `composition`, extra-model cost), not as an
  invented per-model price.
- **Rules as printed.** Summarise each army rule, unit rule, wargear item and psychic power
  in your own words. These books were written late in 4th edition; where a rule leans on a
  mechanic that the 4th edition core rules in `/home/claude/bok/bok/rules/` do not have
  (for example a 5th edition term), record the rule as printed and add an `edition_note`
  saying what it relies on. Do not rewrite the rule.
- **OCR.** Text for your scan is being produced while you work and lands in
  `/home/claude/bok/text/<slug>/pNNNN.txt` (NNNN = PDF page). If a page's file is not there
  yet, work from the page image; do not wait and do not run OCR yourself. A contact sheet
  (`pdftoppm -r 25 -gray` then ImageMagick `montage`) is a quick way to map the book.
- **Page map first.** Record in `faction.yaml` the PDF-to-printed page relation, any pages
  the scan lacks, pages bound out of order or scanned as double-page spreads, and where
  each section sits. List every missing page in your report.
- Numbers come only from rendered page images (or, for a file whose assignment says it has
  a real text layer, from that text, with the tables checked against images).
- Special characters go in `units-special-characters.yaml` with `epithet:` for printed
  subtitles. Do not write `title:` lines on units and do not edit `lists.yaml`.
- Missions, campaign rules and hobby sections: missions with game rules go in
  `scenarios.yaml` (see `/home/claude/bok/bok/factions/genestealer-cult/scenarios.yaml`);
  painting, modelling and background are skipped.
- Do not use any memory tools. Nothing in this task should be saved to memory.
- Run `python3 -I /home/claude/bok/scripts/check_factions.py` and fix everything it reports
  for your folder. Touch nothing outside your faction folder and your tmp folder
  `/home/claude/bok/tmp/<slug>/`.
- Write files as you go (HQ first, then the other slots, then armoury/wargear/weapons), so
  finished parts survive if you run out of time.
- Final report, at most 450 words: units per slot, special characters, page map and
  missing pages, every unclear or unreadable value, every rule that relies on something
  outside the 4th edition core rules, and schema gaps you had to work around.
