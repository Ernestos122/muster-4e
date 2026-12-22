# Feral Orks: Chapter Approved 2004

A period army list for play under the 4th edition rules. Source: chapter-approved-2004. Strategy Rating 1. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Feral Orks use the Ork special rules** (p. 11). Feral Orks follow the army special rules of Codex Orks. The article names mixed armour within a unit, choppas, the Ork Mob rule, Grot mobs used as cover and the Power of the Waaagh!.
- The Madboyz entry says other Orks never mob up with them, so Mobbing Up is in use as well.
- For Mixed Armour the 4th edition core rule is the one to use.

**Wyrdboyz** (p. 11). A Wyrdboy is a psyker who may use one of his two powers each turn. He is spared the usual Perils of the Warp but risks an 'Eadbang instead, and when he is on his own he must test to stay in the fight.
- Although he is an independent character, a Wyrdboy with no unit around him is treated as a one-model unit and takes a Last Man Standing test at the start of each turn.
- 'Eadbang: he is never attacked by Daemons from the Warp. If he rolls a 2 or a 12 when using a power he takes one hit of Strength D6 instead.
- A Wyrdboy stikk lets him re-roll the Strength of an 'Eadbang.
- The powers are in psychic.yaml.

**Pigdoks** (p. 11). Feral Orks have no Meks or Mad Doks. Their Pigdoks tend the tribe's beasts, and before the game each one may try to dope a unit with stimulants.
- Each Pigdok may try once, on one unit of Boarboyz, Squiggoths, Herdas or Madboyz.
- Roll a D6: it works on a 6. Each Grot Styboy assisting the Pigdok adds +1 to the roll.
- A doped unit has +1 Strength for the whole game. A unit may only be doped once.
- A Pigdok in the army also unlocks Cyboars for Boarboyz and the stikkbomb chucka for Junkatrukks; one in the Warboss's retinue lets that unit be mounted at all (p. 12).

**Characters and the Feral Ork Armoury** (p. 11). A character upgraded from a mob keeps that mob's basic weapons and wargear and may add items from the Feral Ork Armoury within the usual limits on the number of weapons.
- Up to two single-handed weapons, or one single-handed and one two-handed.
- Up to 40 points of wargear per character, or 60 for a Warboss.
- No item twice on one model, except Grots and squigs, of which a character may have three in total.
- Everything bought must be shown on the model.
- The rules for items the article does not describe are in Codex Orks (parent wargear.yaml).

**Booby traps (Trappas)** (p. 13). In a game played with the Jungle Fighting rules of Codex Catachans, each Trappas unit lets the army buy and lay up to three booby traps.
- Traps are placed and set off by the booby trap rules on p. 21 of Codex Catachans (catachans list, cat.booby-traps).
- Every booby trap ignores cover saves.
- A unit that loses one or more models to a booby trap must take a Pinning test.
- Bang Trap: affects only the model that set it off.
- Fire Bomb: small Blast marker centred on the model that set it off. Models wholly under it are hit automatically, models partly under it on a 4+.
- Punji Pit: resolved like the Fire Bomb. Afterwards a suitable terrain piece may be left on the table as difficult terrain for the rest of the game.
- Prices and profiles are in weapons.yaml (booby_traps).

## HQ

### Warboss (Chapter Approved 2004) (1) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warboss | 60 | 5 | 2 | 5 | 4 | 3 | 4 | 4 | 9 | 6+ |

Options:
- Whole squad: may take items from the Armoury
- may lead a warboss bodyguard

- Same profile and price as the parent Warboss. His wargear limit is 60 points, not the parent's 80.
- Without a Bodyguard he is an independent character. With one, he and the Bodyguard are a single unit that uses one HQ choice.
- Only he may take the power claw and the Super Cyboar.
- A mounted Warboss (Boar, Cyboar or Super Cyboar) counts as cavalry. With a Bodyguard he may be mounted only if it includes a Pigdok; on a Super Cyboar the whole retinue must ride Cyboars.

### Warboss's Bodyguard (Chapter Approved 2004) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Nob | 20 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |
| Pigdok | 10 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |

Taken with the Warboss; part of his HQ choice and one unit with him.

Squad: 5-10 Nobz, plus up to 2 Pigdoks.

Options:
- Any model: may take items from the Armoury
- Any model: may take items from the Armoury

- No starting weapons are listed; everything is bought from the Feral Ork Armoury.
- Pigdoks take the place of the parent's Mekboyz and Mad Doks. There is no transport option.
- Each Pigdok may try to dope one unit before the game (fo.pigdoks) and may buy Grot Styboyz.
- This printing rewrites the mounting paragraph. Mounts now depend on a Pigdok being in the retinue, and a mounted Warboss no longer forces the Bodyguard to mount unless he rides a Super Cyboar.
- 'All members of the retinue must be mounted on cyboars' is read as covering the Pigdoks too (fo.call.retinue-mounts).

### Wyrdboy (Chapter Approved 2004) (0-1) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wyrdboy | 50 | 3 | 3 | 3 | 4 | 2 | 3 | 1 | 8 | 6+ |

Options:
- Whole squad: may take items from the Armoury
- Whole squad: minderz (free). If the army has a Brute mob of 10 or more, 2-5 of its Brutes may be detached to form a unit with the Wyrdboy. Not Brutes with upgraded weapons, and not the Brute Nob.

- Without Minderz he is an independent character, but one that must test for Last Man Standing each turn while on his own (fo.wyrdboyz).
- With Minderz he is not an independent character. The Minderz are paid for as part of their Brute mob.
- He may take 'any equipment allowed for Wyrdboyz'; the Wyrdboy stikk is the one item reserved for him.
- The article does not say whether the Brute mob may fall below five models after detaching Minderz.

## Elites

### Brutes (Chapter Approved 2004) (0-2) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Brute | 9 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |
| Nob | +11 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5-20 Brutes.

Equipment: slugga, choppa.

Options:
- Up to 2 models: one of: burna +8; rokkit launcha +10
- Up to 1 model: becomes Nob (+11 pts)

- Same profile and price as the parent's Slugga Boyz. No big shoota option.
- A mob of 10 or more may give up 2-5 plain Brutes as Minderz for the Wyrdboy.

### Trappas (Chapter Approved 2004) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Trappas | 10 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |
| Nob | +10 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5-10 Trappas.

Options:
- Any model: one of: shoota; slugga and choppa
- Whole squad: add flash furs (+2 pts per model)
- Up to 1 model: becomes Nob (+10 pts)
- unit: one of: bang trap +20; fire bomb +20; punji pit +15. requires game Played with the Jungle Fighting rules of Codex Catachans; Each Trappas unit lets the army set up to three booby traps, in any mix

- Infiltrators: they use the mission's Infiltrate rule (usr.infiltrate).
- Slippery: one extra D6 when rolling to move through difficult terrain, which is usr.move-through-cover.
- No upgraded weapons. The mob may mix shootas with slugga-and-choppa models.
- With flash furs each Trappa counts as two models for Mob Size checks.

### Stikk Bommas (Chapter Approved 2004) (0-1) (p. 14)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Boyz | 10 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |
| Nob | +13 | 4 | 2 | 4 | 4 | 2 | 3 | 2 | 7 | 6+ |

Squad: 5-20 Stikk Bommas.

Equipment: slugga, close combat weapon, frag stikkbombz, krak stikkbombz.

Options:
- Up to 2 models: one of: big shoota +12; rokkit launcha +10; burna +8
- Up to 1 model: becomes Nob (+13 pts)

- The Nob is printed with 2 Attacks here (fo.call.nob-attacks).
- Needs a skilled Pigdok in the tribe according to the background, but the entry sets no such condition.
- Not the parent's Stikk Bommas: different slot, limit, size and profile.

## Troops

### Huntas (Chapter Approved 2004) (p. 14)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Hunta | 9 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |
| Nob | +11 | 4 | 2 | 4 | 4 | 2 | 3 | 2 | 7 | 6+ |

Squad: 10-30 Huntas.

Equipment: shoota.

Options:
- Up to 2 models: one of: big shoota +12; rokkit launcha +10; burna +8
- Up to 1 model: becomes Nob (+11 pts)

- The basic Feral Ork: WS 3, BS 3 and 1 Attack, where a Codex Orks Boy has WS 4, BS 2 and 2 Attacks.
- The Nob is printed with 2 Attacks here (fo.call.nob-attacks). His cost is printed '12 pts' in the text and '+11' in the table.

### Wildboyz (Chapter Approved 2004) (p. 14)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wildboyz | 8 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |
| Nob | +12 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 10-30 Wildboyz, one of whom must be upgraded to a Nob.

Equipment: choppa, close combat weapon.

Options:
- Up to 1 model: becomes Nob (+12 pts). Compulsory: Wildboyz must always be accompanied by a Nob

- Smallest mob: 10 x 8 + 12 = 92 points.
- No shooting weapons and no upgraded weapons.
- The Nob is read as an upgrade of one Wildboy, like every other Nob in the list; the entry only says the mob 'must always be accompanied by a Nob'.

### Gretchin Mobz (Chapter Approved 2004) (p. 14)

- Headed 'Gretchin Mobs ... as in Codex Orks'. Profiles, prices, size and rules are the parent's.
- Grot mobs give Feral Orks cover in the usual way (ork.living-shield).

### Madboyz (Chapter Approved 2004) (p. 14)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Madboyz | 7 | 3 | 3 | 4 | 4 | 1 | 2 | 2 | 7 | 6+ |
| Pigdok | 10 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |

Squad: 5-20 Madboyz, plus an optional Pigdok.

Options:
- Any model: one of: shoota; slugga and choppa
- Up to 1 model: pigdok (+10 pts)

**Madboyz.** Madboyz are fearless and ignore every Morale check and Pinning test. Other Orks never mob up with them.

**Disturbed Behaviour.** At the start of each Ork turn roll a D6 for every Madboyz unit that is not in an assault. On a 1 the unit is 'disturbed' and rolls a D6 on the table.

- The Pigdok costs 10 points, from the table; he is read as an extra model, not an upgrade of a Madboy.
- The mob does not use the Mob Rule (it never tests). Whether it tests for the Power of the Waaagh! is not stated.
- A unit a Pigdok may dope before the game (fo.pigdoks).
- 'See the Pigdok special rules' points to fo.pigdoks.

## Fast Attack

### Boarboyz (Chapter Approved 2004) (p. 15)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Boarboy | 12 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |
| Nob | +22 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5-10 Boarboyz.

Equipment: boar.

Options:
- Any model: one of: slugga and choppa; shoota
- Whole squad: add frag stikkbombz (+1 pts per model)
- Whole squad: add krak stikkbombz (+2 pts per model)
- Any model: replace boar with cyboar (+5 pts per model). requires army includes Pigdok
- Up to 1 model: becomes Nob (+22 pts)

- Boarboyz count as cavalry. The 12 points include the boar.
- 'Any of the Boars' may become Cyboars at 5 points each, so a mob can mix the two. A Cyboar rider has a 4+ save and +1 Attack (wargear.yaml).
- The Nob upgrade costs +22, twice what it costs in other mobs. He may carry a bangstikk.
- Mobbing Up is for Orks on foot (parent rule), so it is not listed for this unit.
- A unit a Pigdok may dope before the game.

### Herda (Chapter Approved 2004) (p. 15)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Herda | 9 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |
| Squighound | 5 | 3 | 0 | 3 | 3 | 1 | 2 | 1 | 2 | 6+ |

Squad: One Herda and 10-20 Squighounds: 9 points plus 5 per squig.

Equipment: huge teeth; Herda: slugga, choppa.

Options:
- Herda: may take items from the Armoury

**Pack disperses.** If the Herda is killed the squighounds scatter at the end of that phase. Treat them all as destroyed.

- Smallest pack: 9 + 10 x 5 = 59 points.
- The article gives the pack no unit type or movement rule; it is recorded as infantry. The squighounds' save is printed 6+ (the parent's wargear squighound has none).
- Whether the Herda counts as a Slaver in the Armoury is not stated (fo.call.herda-slaver). Which mob rules a pack of squigs uses is not stated either.
- A unit a Pigdok may dope before the game.

### Junkas (Chapter Approved 2004) (p. 15)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Junkas | 9 | 3 | 3 | 3 | 4 | 1 | 2 | 1 | 7 | 6+ |
| Nob | +12 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5-10 Junka boyz.

Options:
- Any model: one of: shoota; slugga and choppa
- Up to 1 model: one of: big shoota +12; rokkit launcha +10; burna +8
- Up to 1 model: becomes Nob (+12 pts)

Transport: junkatrukk.

- The mob must ride in a Junkatrukk at +30 points, so five Junkas cost at least 45 + 30 = 75 points before the trukk's weapon.
- The parent's Trukk Boyz rule for surviving a wrecked trukk (Bailin' Out) is not given to Junkas.

## Heavy Support

### Squiggoth (Chapter Approved 2004) (p. 16)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Small Squiggoth | 40 | 2 | 3 | 6 | 5 | 3 | 1 | 3 | 7 | 5+ |
| Medium Squiggoth | 50 | 2 | 3 | 7 | 5 | 4 | 1 | 3 | 7 | 5+ |
| Large Squiggoth | 65 | 2 | 3 | 8 | 6 | 5 | 1 | 4 | 7 | 4+ |
| Massive Squiggoth | 90 | 2 | 3 | 9 | 7 | 6 | 1 | 4 | 7 | 4+ |

Squad: A single Squiggoth; each operates independently.

Options:
- one of: twin linked rokkit launcha +20; twin linked big shoota +20; lobba +30; kannon +30. Compulsory: one big gun on a small or medium Squiggoth, two on a large, three on a massive. Each gun is chosen and paid for separately.
- add shoota (+5 pts per model). Up to twice as many Orks with shootas as the Squiggoth has Wounds. They may not disembark and are treated in the same way as vehicle crew.

**Size decides everything.** A Squiggoth's points cost and characteristics depend only on how long the model is, measured from head to tail.

**Firing Platform.** Every weapon the Squiggoth carries may fire even when it moves.

**Monstrous Creature.** A Squiggoth is a monstrous creature. It rolls 2D6 for armour penetration and its close combat attacks ignore armour saves.

- All Squiggoths are fearless and ignore Morale checks and Pinning tests.
- Big gun profiles are the parent's (lobba, kannon, rokkit launcha, big shoota); twin-linked as the core rule (weapons.twin-linked).
- 'A twin-linked rokkit launcha or big shoota at +20 points' is read as both being twin-linked (fo.call.squiggoth-big-shoota).
- This printing has no Crew rule and no Transport rule - a Squiggoth no longer carries passengers who can get off. The Orks on its back only shoot.
- A unit a Pigdok may dope before the game (+1 Strength).

### Lobba Battery (Chapter Approved 2004) (p. 16)

- 'As Big Gunz Battery in Codex Orks': price, krew, size and the 0-2 limit are the parent's.
- Lobbas only - no zzap guns or kannons. No Mek may be added.

## Transport

### Junkatrukk (Chapter Approved 2004) (p. 15)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 30 | 10 | 10 | 10 | 3 | fast, open-topped |

Transport note: Capacity is not printed; the only unit that rides in one is 5-10 Junkas.

Options:
- one of: big shoota +12; rokkit launcha +10; burna +8. 'May be armed with one of the following' - optional, unlike the parent Wartrukk's compulsory gun
- vehicle upgrades: armour plates, big grabber, boarding plank, bolt on big shoota, reinforced ram, vehicle stikkbomb chucka, wrecker ball

**Mechanical failure.** Before the Junkatrukk moves each turn roll a D6. On a 1 something has broken and the vehicle may not move that turn while the crew fix it.

- Available to: Junkas only, who must take one.
- BS 3, one better than the parent Wartrukk; same armour and price.
- A stikkbomb chucka needs a Pigdok in the army.
- Whether it may still shoot in a turn it fails the roll is not stated; only movement is ruled out.

## Armoury

**Single handed weapons:** Choppa 1; Powerclaw 30; Slugga 2.

**Two handed weapons:** Bangstikk 5; Big shoota 12; Burna 12; Grabba stik 5; Shoota 2; 'Uge choppa 5; Rokkit launcha 8.

**Wargear:** Ammo runt 5; Attack Squig 5; Big horns/iron gob 5; Bosspole 3; Boar 5; Cyboar 15; 'Eavy armour 8; Frag stikkbombz 1; Flash furs / Skull trophies / Toof necklace 2; Grot Styboy 5; Krak stikkbombz 2; Shiny bitz 3; Squighound 5; Super Cyboar 30; Waaagh! banner 20; Warpaint 3; Wyrdboy stikk 5.

**Vehicle upgrades:** Armour plates 5; Big grabber 5; Boarding plank 5; Bolt-on big shoota 10; Reinforced ram 5; Stikkbomb chucka 3; Wrecker ball 5.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Gork'll Get 'Em (Wyrdboy power) | 72" | 8 | - | Assault 1, Blast, Blast |

## Wargear

- **Bangstikk** (p. 12): A pole with explosives on the end, usable only by a model mounted on a boar. It attacks vehicles and bunkers in the same way as a krak grenade, but the D6 for armour penetration is doubled.
- **Boar** (p. 12): The rider counts as cavalry.
- **Cyboar** (p. 12): An armoured, bionic boar. The rider counts as cavalry, has a 4+ armour save as if in 'eavy armour, and gains one extra close combat attack.
- **Super Cyboar** (p. 12): Warboss only. Works as a Cyboar but gives him a 3+ armour save, and its 'Big Red Knob' injector lets his whole mounted unit surge forward.
- **Flash furs, skull trophies, toof necklace** (p. 12): Trophies of dangerous prey. A model wearing them counts as two models when the mob's size is counted for Mob Size checks, and for nothing else.
- **Grot Styboy** (p. 12): A Grot who helps a Pigdok with his beasts. Each Styboy assisting adds +1 to the Pigdok's roll to dope a unit.
- **Shiny bitz** (p. 12): A lucky charm. The wearer may re-roll one failed armour save, once per game.
- **Warpaint** (p. 12): Dyes mixed by the Wyrdboy. A painted model is unaffected by a psychic power on a D6 roll of 6. The power still takes effect on everything else it would hit.
- **Wyrdboy stikk** (p. 12): A copper staff. A Wyrdboy who suffers an 'Eadbang may re-roll the Strength of the hit.
- **Huge teeth** (p. 15): What the Herda's squighounds fight with; no special effect is given.
- **Howdahs and turrets** (p. 16): A Squiggoth's big guns ride in howdahs and turrets on its back, so all of them may fire even when the beast moves. See the Squiggoth entry.
- **Bang Trap** (p. 13): Booby trap. Hits only the model that set it off.
- **Fire Bomb** (p. 13): Booby trap. Small Blast marker centred on the model that set it off.
- **Punji Pit** (p. 13): Booby trap. Small Blast marker centred on the model that set it off; may leave a piece of difficult terrain behind.

## Psychic powers

- A Wyrdboy may use one of his two powers per turn. He has both; neither is bought.
- On a roll of 2 or 12 when using a power he suffers an 'Eadbang - one hit of Strength D6 - in place of the usual Perils of the Warp (fo.wyrdboyz).
- The article does not restate how a power is cast; the core Psychic test is used (characters.psychic-powers).

- **Psychic Vomit** (free): Place the Flamer template with its narrow end touching the Wyrdboy. Every model even partly under it takes an automatic Strength 4 hit.
- **Gork'll Get 'Em** (free): A giant green fist or foot comes down on the target. It is a shooting attack - the Wyrdboy needs line of sight and rolls to hit as normal.

