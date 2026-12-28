# Cross-check against outside data

The books are the main source. Outside data is only used to find places worth a
second look, and to fill a gap provisionally when a page is missing.

Method
1. Read the entry in the outside source (profile, points, sometimes option costs).
2. Compare with the BOK entry taken from the book.
3. Where they differ, open the page image again. The book's printed value stands;
   the difference is recorded here with which side was right.
4. Nothing in `factions/` is changed from outside data unless the book page is
   missing, and then the entry is marked `provisional` with its `basis`.

Source used so far: New Recruit wiki, game system "Warhammer 40,000 3rd Edition"
(community data files; profiles and points, no rule text; includes Imperial
Armour and homebrew entries, which are ignored). One page per entry, and the
fetch service allows roughly one page at a time, so a full list takes a while.

Status per unit: match | differs-book-confirmed | differs-book-wrong | not-in-source | todo
Result of the first pass (2026-12-22, New Recruit, by hand): 30 entries compared,
27 match, 3 differ, and in all three the scan confirms the BOK value.

Second pass (2026-12-28): the BattleScribe 3rd edition data files
(github.com/ksnyder1986/Warhammer-40k-3rd-Edition), compared by
`tools/crosscheck_bs.py` against 40 lists. `battlescribe-3e.yaml` holds which
catalogue goes with which list, the counts, and how each difference was settled.
692 profiles compared, 87 differ: every one re-read in the scan favours the BOK
value or is not a real difference (an upgrade cost against a model total, a
later printing, a reused profile). One (Ulrik's Fenrisian Wolf) cannot be settled without a scan this
laptop lacks (`crosscheck-no-scan` in `missing.yaml`). 166 profiles could not be
paired by name and are not compared. The 4th edition codexes, Tau Empire (2005)
and the rulebook lists have no outside data here.

Rerun after changing a list: `python3 tools/crosscheck_bs.py <clone>`. It exits 1
when a difference has no entry under `resolved`; settle it from the scan first.
