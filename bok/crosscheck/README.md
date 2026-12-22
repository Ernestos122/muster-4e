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
Result so far (2026-12-22): 30 entries compared, 27 match, 3 differ, and in all
three the scan confirms the BOK value (the outside data was wrong).
