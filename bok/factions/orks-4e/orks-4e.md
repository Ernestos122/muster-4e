# Orks: Codex Orks 4th ed.

A period army list for play under the 4th edition rules. Source: codex-orks-4e. Strategy Rating 1. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Waaagh!** (p. 31). Once per game the Ork player may call a Waaagh! in his own Shooting phase, though not normally on the first turn. For that turn every friendly Ork infantry unit has Fleet of Foot. Gretchin units never benefit.
- A unit that rolls a 1 for its Waaagh! move has one model take a single wound; it may still move the 1" and assault as normal.
- Units have the rule only if their entry lists it. Ghazghkull replaces it with Prophet of the Waaagh!, and a Weirdboy's sixth power sets off an extra Waaagh!.

**Mob Rule!** (p. 31). An Ork mob may always use the number of Orks in the mob in place of its Leadership value. A mob of 11 or more models is Fearless.

**Furious Charge** (p. 31). Most Ork units have the rulebook's Furious Charge universal special rule, with no changes.

**Decorative models** (p. 31). Grot orderlies, ammo runts, Grot oilers, bomb-squigs and similar helpers give their owner an in-game benefit but are only markers. They have no profile, take up no transport space, and are moved aside or taken off if they get in the way.

**Unique equipment** (p. 31). Wargear used by a single unit is explained on that unit's own page; wargear shared by several units is explained in the wargear section (pp. 89-93).

**Da Big Boss** (p. 97). Each Warboss in the army lets one Nobz mob or one Meganobz mob be taken as a Troops choice instead of Elites. Ghazghkull Thraka gives the same allowance (p. 96).

**Da Big Mek** (p. 97). Each Big Mek in the army lets one Deff Dread be taken as a Troops choice instead of Heavy Support.

**Da Bike Boss** (p. 96). While Wazdakka Gutsmek is in the army, Warbiker mobs may be taken as Troops choices.

**Da Big Dok** (p. 96). In an army that includes Mad Dok Grotsnik, any unit may give its members cybork bodies at +5 points per model.

**Dedicated transport vehicles** (p. 100). A Trukk (or, for Nobz and Meganobz, a Battlewagon) bought with a mob uses no Force Organisation slot but otherwise acts as a separate unit, following the rulebook's transport rules.

## HQ

### Warboss (Codex Orks 4th ed.) (p. 97)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warboss | 60 | 5 | 2 | 5 | 5 | 3 | 4 | 4 | 9 | 6+ |

Squad: 1 Warboss.

Equipment: slugga, choppa, frag stikkbombz.

Options:
- Printed wargear is 'slugga or shoota' (free)
- one of: big choppa +5; power claw +25
- one of: kombi shoota rokkit +5; kombi shoota skorcha +5; twin linked shoota +5
- replace slugga, choppa with mega armour (+40 pts)
- add warbike (+40 pts)
- add ammo runt (+3 pts)
- add attack squig (+15 pts)
- add cybork body (+10 pts)
- add bosspole (+5 pts)
- add eavy armour (+5 pts)

- Da Big Boss: each Warboss lets one Nobz or Meganobz mob be taken as a Troops choice.
- He may not have both mega armour and a warbike (printed footnote).
- On a warbike he becomes a Bike with Toughness 5(6) and a 4+ save (warbike rules, p. 46).
- The slugga options are written as replacing the slugga; whether a Warboss who chose a shoota may take them instead is not stated (encoded as slugga only).

### Big Mek (Codex Orks 4th ed.) (p. 97)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Big Mek | 35 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 8 | 6+ |

Squad: 1 Big Mek.

Equipment: slugga, choppa, mekboys tools.

Options:
- Printed wargear is 'slugga or shoota' (free)
- one of: burna +20; power claw +25
- one of: kombi shoota rokkit +5; kombi shoota skorcha +5; kustom mega blasta +15
- one of: mega armour +40; shokk attack gun +60; kustom force field +50; warbike +40. The entry prints the heading 'Replace slugga with one of the following' twice. The second list (mega armour, shokk attack gun, kustom force field, warbike) is recorded as printed: one of the four, in exchange for the slugga. Whether it can be combined with a choice from the first slugga list is not stated.
- add ammo runt (+3 pts)
- add cybork body (+10 pts)
- add eavy armour (+5 pts)
- add bosspole (+5 pts)
- add attack squig (+15 pts)
- May be accompanied by up to three Grot oilers

- Da Big Mek: each Big Mek lets one Deff Dread be taken as a Troops choice.
- The shokk attack gun's 2D6 Strength and mishap chart are in wargear.yaml (p. 35).
- Only the Big Mek is an Independent Character; Meks in Burna Boyz and Lootas mobs are not (p. 34).

### Weirdboy (Codex Orks 4th ed.) (p. 97)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Weirdboy | 55 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 1 Weirdboy.

Options:
- Upgrade to Warphead (+30 pts)

**Weirdboy psychic powers.** A Weirdboy is a psyker who cannot choose his power. At the start of each Ork Shooting phase he must take a Psychic test and, if he passes, roll a D6 on the six-power table in psychic.yaml.

**Warphead.** Each turn a Warphead may re-roll the D6 that decides which psychic power he uses.

- The entry lists no wargear at all for a Weirdboy (no slugga or choppa) and no options other than Warphead.

### Ghazghkull Thraka (p. 96)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ghazghkull | 225 | 6 | 2 | 5 | 5 | 4 | 4 | 5 | 9 | 2+ |

Squad: 1 (Unique).

Equipment: cybork body, bosspole, mega armour, frag stikkbombz, big shoota, adamantium skull.

Options:
- add ammo runt (+3 pts)

**Prophet of the Waaagh!.** Ghazghkull's Waaagh! replaces the army's normal one. It may be called at any time, once per game and not on the first turn, and lasts for the rest of that player turn and the whole of the following player turn.
- While it lasts, every Ork infantry unit counts as having rolled a 6 for its Waaagh! move.
- While it lasts, all friendly units that are not falling back are Fearless.
- While it lasts, Ghazghkull's saving throw is invulnerable.
- There can never be more than one Waaagh! in a turn, so it cannot be combined with a Weirdboy's.

- His big shoota replaces the twin-linked shoota built into the mega armour; the suit's power klaw remains.
- Adamantium skull: +2 Attacks on the charge instead of +1, and immunity to Instant Death.
- Da Big Boss: allows one Nobz or Meganobz mob as a Troops choice, like a Warboss.
- Slow and Purposeful comes with the mega armour (p. 39); the entry does not list it separately.

### Mad Dok Grotsnik (p. 96)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Dok Grotsnik | 160 | 5 | 2 | 4 | 5 | 3 | 3 | 4 | 9 | 4+ |

Squad: 1 (Unique).

Equipment: power claw, slugga, urty syringe, doks tools, cybork body.

**One Scalpel Short of a Medpack.** Grotsnik is Fearless and so is any unit he joins. He, and any unit he is with, must always move as fast as possible towards the nearest enemy and assault it if able. Once he has joined a unit he cannot leave it unless he is its last surviving member.

- The army list entry lists Fearless as a special rule; the character page gives it as part of One Scalpel Short of a Medpack. Neither lists Mob Rule.
- Da Big Dok: any unit in his army may buy cybork bodies at +5 points per model.
- His dok's tools give Feel No Pain to the unit he is with.

### Wazdakka Gutsmek (p. 96)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wazdakka | 180 | 5 | 2 | 4 | 5(6) | 3 | 3 | 4 | 9 | 4+ |

Squad: 1 (Unique).

Equipment: bike of the aporkalypse, dakkakannon, kustom mega blasta, power claw, slugga, mekboys tools, frag stikkbombz, bosspole.

- The Bike of the Aporkalypse follows all the warbike rules (p. 46: Toughness bonus, 4+ save, Exhaust Cloud cover save) and lets him fire in a turn in which he turbo-boosts.
- The dakkakannon (24", S8, AP 4, Assault 4) is mounted on the bike; the wargear lists name only the bike.
- Da Bike Boss: Warbiker mobs may be taken as Troops choices.

### Old Zogwort (p. 96)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Old Zogwort | 145 | 4 | 0 | 3 | 5 | 3 | 2 | 2 | 8 | 6+ |

Squad: 1 (Unique).

Equipment: nest of vipers.

**Zogwort's Curse.** A psychic power Zogwort may use instead of rolling on the Weirdboy table. He picks an Independent Character in line of sight; if it is within 18" both players roll a D6, and if the Ork player rolls higher the target is replaced by a Squig. Full entry in psychic.yaml.

- Nest of Vipers: D6 extra Attacks at Initiative 4, and all his attacks are poisoned (wound on 2+).
- He is a Warphead, so he may re-roll the D6 for his Weirdboy power each turn.
- Ballistic Skill 0 as printed on both pages.

## Elites

### Nobz (p. 98)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Nob | 20 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |
| Painboy | 30 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 3 to 10 Nobz.

Equipment: slugga, choppa; Painboy: doks tools, urty syringe.

Options:
- Whole squad: The entire mob may be upgraded to Nob Bikers (+25 pts per model)
- Whole squad: add frag stikkbombz (+1 pts per model)
- Any model: one of: big choppa +5; power claw +25
- Any model: one of: twin linked shoota +5; kombi shoota rokkit +5; kombi shoota skorcha +5
- Any model: add eavy armour (+5 pts per model)
- Any model: add bosspole (+5 pts per model)
- Any model: add waaagh banner (+15 pts per model)
- Any model: add ammo runt (+3 pts per model)
- Up to 1 model: becomes Painboy with doks tools, urty syringe (+30 pts)
- Painboy: add grot orderly (+5 pts). requires option painboy
- Whole squad: All models in the Painboy's unit may have cybork bodies (+5 pts per model). requires option painboy

Transport: trukk; battlewagon.

- Nob upgrades are bought per model and need not match across the mob.
- Nob Bikers (45 points each before other upgrades) ride warbikes: Bikes with +1 Toughness, a 4+ armour save, Exhaust Cloud and twin-linked dakkaguns (p. 46). The entry prints no separate Nob Biker profile.
- The Painboy gives the mob Feel No Pain (dok's tools); cybork bodies for the mob are available only if it has a Painboy.
- A Waaagh! banner gives the mob +1 Weapon Skill.
- May be taken as a Troops choice under Da Big Boss (one mob per Warboss or Ghazghkull).
- Trukk capacity is 12 and Battlewagon 20; the entry sets no size limit for taking either.

### Meganobz (p. 98)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Meganob | 40 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 2+ |

Squad: 3 to 10 Meganobz.

Equipment: mega armour, frag stikkbombz.

Options:
- Any model: Replaces the twin-linked shoota built into the mega armour

Transport: battlewagon; trukk (squad of 6 or fewer).

- Mega armour includes a twin-linked shoota and a power klaw and makes the wearer Slow and Purposeful.
- Each Meganob counts as two models in a transport, so six fill a Trukk and ten a Battlewagon.
- May be taken as a Troops choice under Da Big Boss (one mob per Warboss or Ghazghkull).

### Burna Boyz (Codex Orks 4th ed.) (p. 98)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Burna Boy | 15 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |
| Mek | 0 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |

Squad: 5 to 15 Burna Boyz.

Equipment: burna; Mek: mekboys tools, kustom mega blasta.

Options:
- Up to 3 models: becomes Mek with mekboys tools, kustom mega blasta (free)
- Mek: one of: slugga and choppa; big shoota; rokkit launcha +5. requires option meks
- Mek: add grot oiler (+5 pts per model). requires option meks

- A burna is either a Strength 4, AP 5 template weapon or a power weapon in the assault, not both in one turn.
- Up to three Burna Boyz become Meks at no cost; a Mek pays 15 points like any other model.
- No transport option and no Nob.

### Tankbustas (Codex Orks 4th ed.) (p. 99)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Tankbusta | 15 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |
| Nob | 10 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5 to 15 Tankbusta Boyz.

Equipment: rokkit launcha, tankbusta bombz.

Options:
- add bomb squig
- Up to 2 models: replace rokkit launcha with tankhammer (free)
- Up to 1 model: becomes Nob (+10 pts)
- Nob: replace rokkit launcha with power claw (+15 pts). requires option nob
- Nob: add eavy armour (+5 pts). requires option nob
- Nob: add bosspole (+5 pts). requires option nob

**Glory Hogs.** If an enemy vehicle is in line of sight, the Tankbustas must try to shoot at and/or assault a vehicle, whatever the range. With no vehicle in sight they choose targets normally.

- Tankbusta bombz work like krak grenades with armour penetration 2D6+6; a tankhammer is two-handed and Strength 10.
- No transport option.

### Lootas (Codex Orks 4th ed.) (p. 99)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Loota | 15 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |
| Mek | 0 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |

Squad: 5 to 15 Lootas.

Equipment: deffgun; Mek: mekboys tools, kustom mega blasta.

Options:
- Up to 3 models: becomes Mek with mekboys tools, kustom mega blasta (free)
- Mek: one of: slugga and choppa; big shoota; rokkit launcha +5. requires option meks
- Mek: add grot oiler (+5 pts per model). requires option meks

- Deffguns are Heavy D3: one D3 is rolled each Shooting phase for the whole mob's rate of fire, after the target is chosen.
- Up to three Lootas become Meks at no cost.
- No transport option and no Nob.

### Kommandos (Codex Orks 4th ed.) (p. 99)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Kommando | 10 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |
| Nob | 10 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5 to 15 Kommandos.

Equipment: slugga, choppa, frag stikkbombz.

Options:
- Up to 2 models: one of: big shoota +5; rokkit launcha +10; burna +15
- Up to 1 model: becomes Nob (+10 pts)
- Nob: one of: big choppa +5; power claw +25. requires option nob
- Nob: add eavy armour (+5 pts). requires option nob
- Nob: add bosspole (+5 pts). requires option nob
- Instead of a Nob, one mob may be led by Boss Snikrot

- Infiltrate and Move Through Cover are the rulebook's universal special rules.
- Whether Boss Snikrot is added to the mob or replaces one Kommando is not stated; 'instead of a Nob' is taken to mean he is an extra 85-point model in place of the Nob upgrade.
- No transport option.

### Boss Snikrot (p. 99)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Boss Snikrot | 85 | 5 | 2 | 5 | 4 | 2 | 3 | 4 | 8 | 6+ |

Equipment: frag stikkbombz, morks teeth.

**Ambush.** Snikrot and his mob may be held in Reserve, and when they become available they may move on from any table edge.

**Killa Reputation.** When Snikrot and his mob win a close combat, the losing enemy takes a further -1 to its Leadership.

- Bought through the Kommandos entry instead of a Nob: one Kommando mob in the army may be led by him for 85 points. He is not an Independent Character and uses no slot of his own.
- Mork's Teeth count as an additional close combat weapon and let him re-roll all failed to-hit rolls in an assault.

## Troops

### Ork Boyz (p. 100)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Boy | 6 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |
| 'Ard Boy | 10 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 4+ |
| Nob | 10 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |
| 'Ard Boy Nob | 10 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 4+ |

Squad: 10 to 30 Ork Boyz.

Equipment: slugga, choppa.

Options:
- Whole squad: add frag stikkbombz (+1 pts per model)
- Whole squad: replace slugga, choppa with shoota (free)
- Up to 1 model: For every ten Orks in the mob, one Ork may exchange his slugga or shoota
- Whole squad: One mob per army may be upgraded to 'Ard Boyz (+4 pts per model)
- Up to 1 model: becomes Nob (+10 pts)
- Nob: one of: big choppa +5; power claw +25. requires option nob
- Nob: add eavy armour (+5 pts). requires option nob
- Nob: add bosspole (+5 pts). requires option nob

Transport: trukk (squad of 12 or fewer).

- A mob of 12 models or fewer may take a Trukk as a dedicated transport.
- 'Ard Boyz cost 10 points each (6 + 4) and wear 'eavy armour (4+ save); only one mob in the army may be 'Ard Boyz.
- An Ork carrying a big shoota or rokkit launcha gives up his slugga (keeping the choppa) or, in a shoota mob, his shoota.
- The whole mob takes stikkbombz or shootas, or none of it does.

### Gretchin (p. 100)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Gretchin | 3 | 2 | 3 | 2 | 2 | 1 | 2 | 1 | 5 | - |
| Runtherd | 10 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |

Squad: 10 to 30 Gretchin and 1 to 3 Runtherds.

Equipment: grot blasta; Runtherd: grabba stik, slugga, squighound.

Options:
- Runtherd: replace grabba stik with grot prod (+5 pts per model)

**It's a Grot's Life.** If the Gretchin mob moves into a minefield, take the minefield marker off the table and remove 3D6 Gretchin.

- One Runtherd must be bought for every ten Gretchin, at +10 points each: 10-19 Gretchin need one, 20-29 two, 30 three (reading used; the entry says 'for every ten Gretchin you must take one').
- Furious Charge, Mob Rule and Waaagh! belong to the Runtherds only; Gretchin units never gain Fleet from a Waaagh! (p. 31).
- The squig hound lets a failed Morale test be re-rolled at the cost of D3 Gretchin.
- No transport option.

## Fast Attack

### Stormboyz (Codex Orks 4th ed.) (p. 101)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Stormboy | 12 | 4 | 2 | 3 | 4 | 1 | 2 | 2 | 7 | 6+ |
| Nob | 10 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5 to 20 Stormboyz.

Equipment: slugga, choppa, rokkit pack, frag stikkbombz.

Options:
- Up to 1 model: becomes Nob (+10 pts)
- Nob: one of: big choppa +5; power claw +25. requires option nob
- Nob: add eavy armour (+5 pts). requires option nob
- Nob: add bosspole (+5 pts). requires option nob
- Instead of a Nob, one mob may be led by Boss Zagstruk

- Rokkit packs count as jump packs. Each time the mob uses them to move or fall back roll a D6: add the roll in inches to the move, and on a 1 remove one Stormboy as a casualty.
- Whether Boss Zagstruk is added to the mob or replaces one Stormboy is not stated; he is recorded as an extra 85-point model in place of the Nob upgrade.

### Warbuggies (p. 101)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 30 | 10 | 10 | 10 | 2 | fast, open-topped |

Squad: 1 to 3 Warbuggies (vehicle squadron).

Equipment: twin linked big shoota.

Options:
- Any model: one of: twin linked rokkit launcha +5; skorcha +10
- Any model: add red paint job (+5 pts per model)
- Any model: add grot riggers (+5 pts per model)
- Any model: add armour plates (+10 pts per model)
- Any model: becomes Wartrakk with trakk units (+5 pts per model)

- The unit page (p. 49) gives one profile for Warbuggy, Wartrakk and Skorcha: BS 2, armour 10/10/10, fast, open-topped.
- A Skorcha (+10) swaps the twin-linked big shoota for a skorcha and has trakk units; a Wartrakk (+5) keeps its gun and gains trakk units. Trakk units allow Dangerous Terrain tests to be re-rolled.
- Whether a Skorcha must also pay the +5 Wartrakk upgrade is not stated; p. 49 says the Skorcha upgrade already includes the trakk units.

### Warbikers (p. 101)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warbiker | 25 | 4 | 2 | 3 | 4(5) | 1 | 2 | 2 | 7 | 4+ |
| Nob | 10 | 4 | 2 | 4 | 4(5) | 1 | 3 | 3 | 7 | 4+ |

Squad: 3 to 12 Warbikes.

Equipment: choppa, warbike, slugga, twin linked dakkagun.

Options:
- Up to 1 model: becomes Nob (+10 pts)
- Nob: one of: big choppa +5; power claw +25. requires option nob
- Nob: add bosspole (+5 pts). requires option nob

**Exhaust Cloud.** Warbikers always have a 4+ cover save from the smoke their bikes throw out.

- No Waaagh! rule: neither the unit page nor the army list entry gives it to Warbikers.
- The army list prints 'Dakkagun' in the wargear; p. 46 says warbikes mount twin-linked dakkaguns (18", S5, AP 5, Assault 3).
- Toughness 5 is used for everything except Instant Death, which uses 4.
- May be taken as Troops choices if Wazdakka Gutsmek is in the army (Da Bike Boss).
- The Nob has no 'eavy armour option (the bike already gives a 4+ save).

### Deffkoptas (p. 101)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Deffkopta | 35 | 4 | 2 | 3 | 4(5) | 2 | 2 | 2 | 7 | 4+ |

Squad: 1 to 5 Deffkoptas.

Equipment: choppa, twin linked big shoota.

Options:
- Any model: one of: twin linked rokkit launcha +10; kustom mega blasta +5
- Any model: add bigbomm (+15 pts per model)
- Any model: add buzzsaw (+25 pts per model)

- Jetbikes in all respects, with the Scouts and Hit and Run universal special rules.
- A buzzsaw counts as a power klaw; the bigbomm is a one-use large blast (wargear.yaml).

### Boss Zagstruk (p. 101)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Boss Zagstruk | 85 | 5 | 2 | 4 | 4 | 2 | 3 | 4 | 9 | 4+ |

Equipment: rokkit pack, frag stikkbombz, cybork body, choppa, slugga, vulchas klaws.

**Swoop Attack.** Zagstruk and his Stormboyz (Da Vulcha Boyz) must arrive by Deep Strike. They may not shoot on the turn they arrive but may assault. If they do assault that turn, remove D3 Stormboyz at the start of the combat as crash-landing casualties.

**Violent Temper.** Whenever his unit fails a Morale check it counts as having passed, but one Stormboy is removed as a casualty. This does not apply once Zagstruk is on his own.

- Bought through the Stormboyz entry instead of a Nob: one Stormboyz mob in the army may be led by him for 85 points. He is not an Independent Character and uses no slot of his own.
- Da Vulcha's Klaws: on a turn he charges he counts as having a power klaw that strikes at normal Initiative (4 with Furious Charge).
- Cybork body gives a 5+ invulnerable save. The 4+ armour save is printed on his profile; no 'eavy armour is listed in his wargear.

## Heavy Support

### Battlewagon (Codex Orks 4th ed.) (p. 102)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 90 | 14 | 12 | 10 | 2 | tank, open-topped |

Transport note: 20 models, or 12 with a killkannon; a model in mega armour counts as two.

Squad: 1 Battlewagon.

Options:
- add killkannon (+60 pts). {'transport': 12}
- add ard case (+15 pts)
- add deff rolla (+20 pts)
- add red paint job (+5 pts)
- add grot riggers (+5 pts)
- add stikkbomb chucka (+5 pts)
- add armour plates (+10 pts)
- add boarding plank (+5 pts)
- add wrecker ball (+10 pts)
- add grabbin klaw (+5 pts)
- add reinforced ram (+5 pts)
- A single big gun (does not include crew)
- Up to four in any mix, priced per gun

- The entry lists no standard weapons; an unupgraded Battlewagon is unarmed.
- With an 'ard case it is no longer open-topped and has five fire points (two each side, one rear) and three access points (one each side, one rear) (p. 55).
- May not take both a deff rolla and a reinforced ram.
- As a dedicated transport for Nobz or Meganobz it may not have the killkannon (p. 98).
- Printed examples: 'Gorbag's Gobsmasha' (killkannon, 'ard case, armour plates, kannon, 2 rokkit launchas) 210 points - the listed prices add up to 205; 'Da Gorespeeda' (red paint job, grot riggers, stikkbomb chukka, 4 big shootas) 125 points - agrees; 'Da Bonecruncha of Bork' (grabbin' klaw, deff rolla, wreckin' ball, boarding plank) 140 points - the listed prices add up to 130. The option prices are recorded as printed.

### Deff Dread (p. 102)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 75 | 12 | 12 | 10 | 2 | 4 | 5 | 2 | 3 | walker |

Squad: 1 Deff Dread.

Equipment: dreadnought close combat weapon, dreadnought close combat weapon.

Options:
- The Deff Dread must take two of the following (the same choice may be taken twice)
- add grot riggers (+5 pts)
- add armour plates (+10 pts)

- Two Dreadnought close combat weapons as standard; each additional one bought adds +1 Attack (so 4 or 5 Attacks).
- The 75 points do not include the two compulsory arm choices, so the cheapest Deff Dread is 85 points.
- Whether the same item may be chosen twice is not stated; the wording 'must take two of the following' is taken to allow it.
- May be taken as a Troops choice under Da Big Mek (one per Big Mek).
- The unit page (p. 52) prints no special rules or wargear rules.

### Killa Kans (p. 102)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 35 | 11 | 11 | 10 | 3 | 2 | 5 | 2 | 2 | walker |

Squad: Vehicle squadron of 1 to 3 Killa Kans.

Equipment: dreadnought close combat weapon.

Options:
- Any model: one of: big shoota +5; rokkit launcha +15; kustom mega blasta +20; skorcha +5; grotzooka +10
- Any model: add grot riggers (+5 pts per model)
- Any model: add armour plates (+10 pts per model)

- The 35 points do not include the compulsory weapon, so the cheapest Killa Kan is 40 points.
- Ballistic Skill 3 (a Gretchin pilot). Rokkit launcha and kustom mega-blasta cost more here than on a Deff Dread.

### Flash Gitz (Codex Orks 4th ed.) (p. 103)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Flash Git | 25 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 4+ |
| Painboy | 30 | 4 | 2 | 4 | 4 | 2 | 3 | 3 | 7 | 6+ |

Squad: 5 to 10 Flash Gitz.

Equipment: eavy armour, snazzgun, gitfinda; Painboy: doks tools, urty syringe.

Options:
- Whole squad: add snazzgun more dakka (+5 pts per model)
- Whole squad: add snazzgun shootier (+5 pts per model)
- Whole squad: add snazzgun blasta (+5 pts per model)
- add ammo runt
- One Flash Gitz mob may be led by Kaptin Badrukk
- Up to 1 model: becomes Painboy with doks tools, urty syringe (+30 pts)
- Painboy: add grot orderly (+5 pts). requires option painboy
- Whole squad: add cybork body (+5 pts per model). requires option painboy

- Snazzguns: 24" S5 Assault 1 with AP D6 rolled once per Shooting phase for the unit. More dakka (Assault 2), shootier (S6) and blastas (AP roll -1, Gets Hot!) are bought for the unit as a whole; any or all three may be taken.
- Gitfindas let the mob measure range before declaring a target.
- Ammo runts cost +5 each here (+3 elsewhere in the list). The Painboy loses his 4+ save along with the 'eavy armour.
- Whether Kaptin Badrukk is an extra model or replaces a Flash Git is not stated; he is recorded as an extra +135-point model.
- No transport option.

### Big Gunz (p. 103)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Gretchin | 3+ | 2 | 3 | 2 | 2 | 1 | 2 | 1 | 5 | - |
| Runtherd | 10 | 4 | 2 | 3 | 4 | 2 | 2 | 3 | 7 | 6+ |

Squad: 1 to 3 Big Gunz, each with 2 Grot krew.

Equipment: ; Runtherd: grabba stik, slugga, squighound.

Options:
- Whole squad: All the Big Gunz in the battery must be the same type
- add ammo runt
- Up to six additional Grot krew
- Up to 1 model: runtherd (+10 pts)
- Runtherd: replace grabba stik with grot prod (+5 pts). requires option runtherd

- 20 points per gun, which includes two Gretchin krew; kannons at no extra cost, lobbas +5 per gun, zzap guns +10 per gun.
- The Gretchin krew carry no wargear and have no special rules. The Runtherd here is given Furious Charge only (no Mob Rule or Waaagh!).
- The Big Gun profile on p. 51 is BS 3, armour 10/10/10, type Artillery.

### Looted Wagon (p. 103)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 35 | 11 | 11 | 10 | 2 | tank, open-topped |

Transport note: 12 models (mega armour counts as two); none at all with a boomgun.

Squad: 1 Looted Wagon.

Options:
- May take one of the following
- Up to two, priced per gun
- add ard case (+10 pts)
- add red paint job (+5 pts)
- add grot riggers (+5 pts)
- add stikkbomb chucka (+5 pts)
- add armour plates (+10 pts)
- add boarding plank (+5 pts)
- add wrecker ball (+10 pts)
- add reinforced ram (+5 pts)
- add grabbin klaw (+5 pts)

**Don't Press Dat!.** Roll a D6 for each Looted Wagon at the start of every Ork Movement phase. On a 1 it must drive straight forward as far as it can; it may Tank Shock an enemy unit in doing so, and its passengers may not disembark that turn.

- The army list entry is headed 'Page 59'; the Looted Wagon's rules are actually on p. 54 (p. 59 is Mad Dok Grotsnik).
- The entry lists no standard weapons. The unit page calls the profile 'Looted Vehicle'.
- With an 'ard case (+10 here, +15 on a Battlewagon) it is no longer open-topped and has three fire points (one each side, one rear) and one rear access point.
- p. 54 says a wagon without the boomgun carries 12 models; p. 103 says a wagon with a boomgun loses its transport capacity altogether.

### Kaptin Badrukk (p. 103)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Kaptin Badrukk | 135 | 5 | 2 | 4 | 4 | 2 | 3 | 4 | 9 | 3+ |

Equipment: goldtoof armour, da rippa, powder grotz, bosspole, slugga, choppa, gitfinda, frag stikkbombz.

- Bought through the Flash Gitz entry: one Flash Gitz mob in the army may be led by him for +135 points. He is not an Independent Character and uses no slot of his own.
- Goldtoof armour: 3+ save and a 5+ invulnerable save. Da Rippa: 24", S7, AP 2, Assault 3, Gets Hot!.
- Da Powder Grotz are three ammo runts of his own, in addition to any the mob buys.
- The book does not print '(Unique)' for him, but only one mob may take him.

## Transport

### Trukk (p. 100)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 35 | 10 | 10 | 10 | 2 | fast, open-topped |

Transport note: 12 models; a model in mega armour counts as two.

Squad: 1 Trukk.

Equipment: big shoota.

Options:
- replace big shoota with rokkit launcha (+5 pts)
- add red paint job (+5 pts)
- add grot riggers (+5 pts)
- add stikkbomb chucka (+5 pts)
- add armour plates (+10 pts)
- add boarding plank (+5 pts)
- add wrecker ball (+10 pts)
- add reinforced ram (+5 pts)

**Ramshackle.** When a Trukk suffers a Vehicle Destroyed or Vehicle Explodes result, roll a D6 on the Ramshackle table and apply that instead of the normal effect. With several such results at once, roll a die for each and apply only the lowest.

- Fast and open-topped; no 'ard case option, so it is always open-topped.

## Armoury

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Big shoota | 36" | 5 | 5 | Assault 3 |
| Shoota | 18" | 4 | 6 | Assault 2 |
| Slugga | 12" | 4 | 6 | Pistol |
| Rokkit launcha | 24" | 8 | 3 | Assault 1 |
| Skorcha | Template | 5 | 4 | Assault 1, Template |
| Kustom mega-blasta | 24" | 8 | 2 | Assault 1, Gets hot |
| Burna | Template | 4 | 5 | Assault 1, Template |
| Deffgun | 48" | 7 | 4 | Heavy D3 |
| Dakkagun | 18" | 5 | 5 | Assault 3 |
| Snazzgun | 24" | 5 | D6 | Assault 1 |
| Grot blasta | 12" | 3 | - | Assault 1 |
| Grotzooka | 18" | 6 | 5 | Heavy 2, Blast |
| Kannon (Frag) | 36" | 4 | 5 | Heavy 1, Blast |
| Kannon (Shell) | 36" | 8 | 3 | Heavy 1 |
| Lobba | G48 | 5 | 5 | Heavy 1, Blast, Barrage |
| Zzap gun | 36" | 2D6 | 2 | Heavy 1 |
| Da Rippa | 24" | 7 | 2 | Assault 3, Gets hot |
| Dakkakannon | 24" | 8 | 4 | Assault 4 |
| Bigbomm | - | 4 | 5 | Special, Large blast |
| Shokk attack gun | 60" | 2D6 | 2 | Ordnance 1, Large blast, Ordnance |
| Boomgun | 36" | 8 | 3 | Ordnance 1, Large blast, Ordnance |
| Killkannon | 24" | 7 | 3 | Ordnance 1, Large blast, Ordnance |

## Wargear

- **Choppa** (p. 89): An ordinary close combat weapon. It has no effect on armour saves in this codex.
- **Big choppa** (p. 89): Two-handed close combat weapon that adds +2 to the user's Strength.
- **Power klaw** (p. 89): A power fist in every respect.
- **Slugga** (p. 91): The Ork pistol. Profile in weapons.yaml.
- **Shoota** (p. 91): The Ork rifle, an 18" Assault 2 weapon. Profile in weapons.yaml.
- **Twin-linked shoota** (p. 91): A shoota with re-rolls to hit; built into mega armour and an option for Warbosses and Nobz.
- **Big shoota** (p. 89): Profile in weapons.yaml.
- **Rokkit launcha** (p. 89): Profile in weapons.yaml.
- **Skorcha** (p. 89): Heavy flamethrower using the template. Profile in weapons.yaml.
- **Kustom mega-blasta** (p. 89): Single-shot assault weapon that Gets Hot!. Profile in weapons.yaml.
- **Shoota/rokkit kombi-weapon** (p. 89): A shoota with a rokkit launcha bolted on. The shoota fires normally; the rokkit launcha may be fired once per battle, and never in the same turn as the shoota.
- **Shoota/skorcha kombi-weapon** (p. 89): A shoota with a skorcha bolted on. The shoota fires normally; the skorcha may be fired once per battle, and never in the same turn as the shoota.
- **Stikkbombz** (p. 91): Frag grenades in every respect.
- **Cybork body** (p. 91): 5+ invulnerable save.
- **'Eavy armour** (p. 91): 4+ armour save.
- **Mega armour** (p. 39): 2+ armour save. The suit has a built-in twin-linked shoota and a power klaw, and the wearer is Slow and Purposeful.
- **Ammo runt** (p. 92): Once per game the owner may re-roll one to-hit roll for a shooting attack; the runt is then used up. Decorative model.
- **Attack squig** (p. 92): The character has +1 Attack.
- **Bosspole** (p. 92): Each time the unit fails a Morale test it may inflict one wound on itself (never on the model with the bosspole) to re-roll that test.
- **Waaagh! banner** (p. 33): The mob that includes the banner has +1 Weapon Skill.
- **Warbike** (p. 46): The rider has +1 Toughness (not counted for Instant Death), becomes a Bike, has a 4+ armour save and gains the Exhaust Cloud rule (4+ cover save). The bike carries twin-linked dakkaguns.
- **Rokkit pack** (p. 47): Counts as a jump pack. Each time the unit uses its packs to move or fall back roll a D6: the unit may add that many inches to the move, and on a 1 one Stormboy is removed as a casualty.
- **Mek's tools** (p. 34): A Mek who starts his Shooting phase inside a vehicle or in base contact with one may try a repair instead of shooting: on a D6 roll of 4+ one Weapon Destroyed or Immobilised result is cancelled (a repaired weapon may fire that same phase). On a 1 the vehicle counts as shaken.
- **Grot oiler** (p. 34): Lets the Mek re-roll one failed Mek's tools roll; the oiler is then removed. Decorative model.
- **Kustom force field** (p. 34): Every unit within 6" of the Mek has a 5+ cover save, and vehicles within 6" count as obscured targets. It does nothing in an assault.
- **Shokk attack gun** (p. 35): A 60" Ordnance 1 large blast weapon with AP 2 and a Strength of 2D6, rolled after placing the template and before scattering it. It counts as a Heavy weapon for moving and assaulting. A double, or a roll of 11, is also looked up on the chart.
- **Dok's tools** (p. 38): The Painboy's unit has Feel No Pain.
- **'Urty syringe** (p. 38): A poisoned close combat weapon that always wounds on 4+.
- **Grot orderly** (p. 38): Lets the unit re-roll a single Feel No Pain roll; the orderly is then removed. Decorative model.
- **Tankbusta bombz** (p. 42): Used like krak grenades, but with armour penetration 2D6+6.
- **Tankhammer** (p. 42): Two-handed weapon that makes the user Strength 10 in the Assault phase.
- **Bomb-squig** (p. 42): May be let loose instead of the unit shooting. On a D6 roll of 2+ it runs into the nearest enemy vehicle within 18" and causes a Strength 8 hit on the facing towards the Tankbustas; on a 1 it does the same to the nearest friendly vehicle within 18". It is removed once released, whether or not anything was in range. Decorative model, no profile.
- **Deffgun** (p. 43): 48" Strength 7 AP 4, Heavy D3. One D3 is rolled per Shooting phase for the whole unit's number of shots, after the target is chosen.
- **Burna** (p. 45): In the Shooting phase a Strength 4, AP 5 template weapon; or, in an assault, a power weapon. It cannot do both in the same turn.
- **Dakkagun** (p. 46): The warbike's gun: 18" Strength 5 AP 5 Assault 3, fitted twin-linked.
- **Twin-linked dakkaguns** (p. 46): The pair of dakkaguns built into every warbike. The army list entry (p. 101) prints simply 'Dakkagun'.
- **Buzzsaw** (p. 48): The Deffkopta counts as having a power klaw.
- **Bigbomm** (p. 48): Once per game, even after turbo-boosting, the Deffkopta may drop it: centre the large blast template on a model the kopta flew over in its Movement phase, scatter it D6", and resolve hits at Strength 4, AP 5.
- **Trakk units** (p. 49): A Warbuggy upgraded to a Wartrakk or to a Skorcha may re-roll Dangerous Terrain tests.
- **Grot blasta** (p. 50): The Gretchin gun. Profile in weapons.yaml.
- **Grabba stikk** (p. 50): The Runtherd attacks normally, and in each Assault phase he may also make one enemy model in base contact lose an Attack (to a minimum of 1).
- **Grot-prod** (p. 50): A poisoned close combat weapon that always wounds on 4+.
- **Squig hound** (p. 50): Each time the unit fails a Morale test the Runtherd may remove D3 Gretchin as casualties to re-roll it.
- **Kannon** (p. 51): Fires a frag blast or a solid shell, declared each time. Profile in weapons.yaml.
- **Lobba** (p. 51): Guess-range barrage blast weapon. Profile in weapons.yaml.
- **Zzap gun** (p. 51): 36" AP 2 Heavy 1 with Strength 2D6, rolled each time the battery fires. Over 10 kills one Gretchin crewman but still fires at Strength 10. Any glancing or penetrating hit on a vehicle adds a Crew Shaken result.
- **Grotzooka** (p. 53): Killa Kan weapon: 18" Strength 6 AP 5, Heavy 2, Blast.
- **Boomgun** (p. 54): Looted Wagon main gun: 36" Strength 8 AP 3, Ordnance 1, Large Blast. A wagon with one carries no passengers (p. 103).
- **Killkannon** (p. 55): Battlewagon main gun: 24" Strength 7 AP 3, Ordnance 1, Large Blast. It cuts the wagon's transport capacity from 20 to 12.
- **Deff rolla** (p. 55): The Battlewagon may re-roll Dangerous Terrain tests. Any unit it Tank Shocks takes D6 Strength 10 hits, and a unit that chooses Death or Glory takes a further D6 Strength 10 hits on top of the usual effects.
- **Gitfinda** (p. 56): When shooting, the unit may measure the range before it declares its target.
- **Snazzgun** (p. 56): 24" Strength 5 Assault 1 with AP D6, rolled once per Shooting phase for the whole unit after the target is chosen.
- **More dakka** (p. 56): Snazzgun upgrade: the guns become Assault 2.
- **Shootier** (p. 56): Snazzgun upgrade: the guns become Strength 6.
- **Blastas** (p. 56): Snazzgun upgrade: subtract 1 from the AP roll (minimum 1), and the guns Get Hot!.
- **Goldtoof armour** (p. 57): 3+ armour save and a 5+ invulnerable save.
- **Da Rippa** (p. 57): 24" Strength 7 AP 2 Assault 3, Gets Hot!.
- **Da Powder Grotz** (p. 57): Three ammo runts of his own, on top of any ammo runts his Flash Gitz mob buys.
- **Adamantium skull** (p. 58): Ghazghkull gains +2 Attacks when he charges instead of +1, and he is immune to Instant Death.
- **Bike of the Aporkalypse** (p. 60): A warbike (all the warbike rules apply) that lets Wazdakka fire his weapons even in a turn in which he turbo-boosts. It mounts the dakkakannon.
- **Dakkakannon** (p. 60): The gun on Wazdakka's bike: 24" Strength 8 AP 4 Assault 4.
- **Nest of Vipers** (p. 61): Zogwort makes D6 extra Attacks at Initiative 4, and all of his attacks are poisoned, always wounding on 2+.
- **Mork's Teeth** (p. 62): Count as an additional close combat weapon and let Snikrot re-roll every failed to-hit roll in an assault.
- **Da Vulcha's Klaws** (p. 63): In any turn in which he charges, Zagstruk counts as having a power klaw that strikes in normal Initiative order (Initiative 4 with Furious Charge).
- **'Ard case** (p. 93): The vehicle no longer counts as open-topped. Its access points and fire points are then as given in its own entry: Looted Wagon three fire points (one each side, one rear) and one rear access point; Battlewagon five fire points (two each side, one rear) and three access points (one each side, one rear).
- **Armour plates** (p. 93): A Crew Stunned result is treated as Crew Shaken.
- **Boarding plank** (p. 93): One embarked Ork may make his close combat attacks against an enemy vehicle within 2", exactly as if he had disembarked and charged, provided neither vehicle moved more than 12".
- **Grabbin' klaw** (p. 93): At the start of the enemy Movement phase pick one enemy vehicle within 2" of the klaw; on a D6 roll of 4+ it may not move this turn.
- **Grot riggers** (p. 93): An Immobilised vehicle rolls a D6 in each Ork Shooting phase; on 4+ the result is cancelled and it may move again from the next turn.
- **Red paint job** (p. 93): The vehicle moves 1" further in the Movement phase with no penalty for the extra inch (a 13" move counts as 12").
- **Reinforced ram** (p. 93): The vehicle may Tank Shock, counts its front armour as 2 higher (maximum 14) against Death or Glory attacks, and may re-roll Dangerous Terrain tests.
- **Stikkbomb chukka** (p. 93): A unit that disembarks from the vehicle and charges in the same turn counts as having stikkbombs.
- **Wreckin' ball** (p. 93): At the start of the Assault phase, on a D6 roll of 4+, one unengaged enemy unit within 2" takes a Strength 9 hit. It cannot be used if the vehicle moved more than 12" that turn.
- **Dreadnought close combat weapon** (p. 102): Not explained in the codex; the rulebook's Dreadnought close combat weapon. Each one a Deff Dread carries beyond the first two adds +1 Attack (p. 102).

## Psychic powers

- At the start of every Ork Shooting phase the Weirdboy must take a Psychic test; if he passes, roll a D6 on the table to see which power goes off. If he fails, no power is rolled for.
- His Leadership for the test may be replaced by the size of his mob under Mob Rule.
- Frazzle and Zzap count as firing a weapon that phase.
- If the Weirdboy is locked in close combat, results 1, 2 and 3 are not applied; instead he counts as armed with a power weapon for that turn.
- A Warphead (+30 points, p. 97) may re-roll the D6 each turn to get a different power (p. 36). Old Zogwort is a Warphead.

- **'Eadbanger** (+None pts): The power backfires. Resolve a Frazzle blast with the template centred on the Weirdboy himself.
- **Frazzle** (+None pts): Pick an enemy unit in line of sight. If it is within range it is hit automatically by a blast that causes Pinning.
- **Zzap** (+None pts): Pick an enemy unit in line of sight. If it is within range it is hit automatically by a single melta shot.
- **Warpath** (+None pts): Every Ork in the Weirdboy's unit has +1 Attack until the start of the next Ork turn.
- **'Ere We Go** (+None pts): The Weirdboy and any unit he is with are lifted and must be put down anywhere on the table using the Deep Strike rules.
- **Waaagh!** (+None pts): A Waaagh! (p. 31) is called automatically this turn. It does not use up the army's once-per-game Waaagh! and may even happen on the first turn.
- **Zogwort's Curse** (+None pts): Old Zogwort may use this instead of rolling on the Weirdboy table. Pick an Independent Character in line of sight; if it is within 18", both players roll a D6. If the Ork player rolls higher, the target is replaced by an angry Squig controlled by its original owner.

