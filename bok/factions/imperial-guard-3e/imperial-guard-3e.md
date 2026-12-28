# Imperial Guard: Codex Imperial Guard 3rd ed. (1999)

A period army list for play under the 4th edition rules. Source: codex-imperial-guard-3e. Strategy Rating 1. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Infantry Company** (p. 4-5). The list represents a detachment of an Infantry Company - one Command Platoon, Infantry Platoons and attached specialists. A single slot on the chart is often filled by a whole platoon of several squads.
- The smallest legal army is the Command Platoon and two Troops choices.
- Platoon entries in the unit files carry a `platoon` block listing the squads bought with them.
- A model or vehicle that is not part of a squad or squadron is one choice by itself.

**Command Platoons** (p. 5). The Command HQ and up to five heavy weapon squads (Mortar, Fire Support and Anti-tank) are bought together as one HQ choice, but each squad is a separate unit on the table.
- Each squad may deploy in a different place and acts independently.
- The platoon is a single choice when deploying units and when rolling for Reserves.

**Infantry Platoons** (p. 5). Guard infantry are bought by the platoon, not the squad. A Command Section and two to five Infantry squads are one Troops choice, though every squad fights as a separate unit.
- Each squad may deploy in a different place and acts independently.
- The platoon is a single choice when deploying units and when rolling for Reserves.

**Leadership of Officers** (p. 5, 12, 16). An Imperial Guard squad within 12" of a Command HQ or a Command Section may take Morale checks and Pinning tests on the Leadership of that unit's Officer.
- For a Command HQ this stops while its Officer is falling back. The Command Section text has no such exception.
- The Officer's own value is used even when a Commissar is with him, for as long as the Officer is alive.
- A comm-link carries the effect beyond 12" (wargear.yaml).

**Heavy Weapon Teams** (p. 5). A heavy weapon is served by two models, a firer and an ammunition carrier. Losing the carrier changes nothing about how the weapon moves or fires.
- The carrier may shoot his own weapon in the same Shooting phase in which the heavy weapon fires.
- A team is part of its squad and stays with it. It is never a unit of its own.
- Prices in the unit entries are for the team, not per model.

**Commissars (Summary Execution)** (p. 5). When a unit with a Commissar fails a Morale check for any reason, he executes the Officer or Sergeant leading it. No dice are rolled; the leader is removed before the unit falls back and counts as killed for Victory Points.
- The unit must then try to regroup at once on the Commissar's Leadership, even if regrouping would not normally be allowed. If it passes it regroups normally and does not fall back. If it fails, the unit and the Commissar are removed.
- If the enemy kills the Officer or Sergeant, the squad takes a Leadership test on the Commissar's Leadership. Passed, he takes command. Failed, the squad flees and is removed.
- Once the Officer or Sergeant is dead by either means, every Leadership-based test the unit takes uses the Commissar's Leadership.
- If he takes over a Command HQ or Command Section, squads that could have borrowed the Officer's Leadership borrow the Commissar's instead.

**Advisors (assigning Commissars)** (p. 13). Each Commissar is attached to an Officer, starting with the most senior and working down - Colonel, Captain, then Lieutenants. Spare Commissars go to Sergeants of the player's choice.
- The first Commissar must go to the Command HQ. Later ones go to Platoon Command Sections where possible, or to any other Officer in the army.
- Each Commissar joins a separate unit.
- No Commissar may join Hardened Veterans or a vehicle unit.
- He must stay within 2" of the Officer or Sergeant he is assigned to. If that model dies he stays with the unit it led.
- A Commissar with a Rough Rider Sergeant is mounted too, at no cost.

**Weapon options go to ordinary troopers** (p. 4). Weapon options in a unit entry may only be taken by the ordinary troopers of the squad, not by its character.

**Special characters** (p. 22-26). Macharius, Yarrick, Nork Deddog and Schaeffer's Last Chancers may only be used when every player has agreed beforehand to allow special characters. Each is fielded exactly as printed, with no extra equipment or wargear.
- Macharius and Yarrick need an army of 2,000 points or more.

**Battle Honours (Hardened Fighters, Steadfast, Vehicle Battle Honours)** (p. 14, 20, 26). Hardened Veterans and the Last Chancers always have the Hardened Fighters and Steadfast honours. A Vanquisher with a Veteran crew rolls one Vehicle Battle Honour before each battle.
- Hardened Fighters: ignores negative modifiers to Morale checks and regrouping tests.
- Steadfast: may try to regroup even when below half strength.
- Vehicle Battle Honours (D6): 1 Terrifying, 2 Fast, 3 Reinforced armour, 4 Tank Hunters, 5 Hardened Crew, 6 Skilled Gunnery.

## HQ

### Command Platoon (Codex Imperial Guard 1999) (1) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Colonel | 70+ | 4 | 4 | 3 | 3 | 3 | 4 | 3 | 9 | 5+ |
| Captain | 55+ | 4 | 4 | 3 | 3 | 2 | 4 | 3 | 8 | 5+ |
| Veteran Sergeant | +10 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

One HQ choice made of this Command HQ plus 0-5 heavy weapon squads: up to two each of Anti-tank, Fire Support and Mortar squads. It may also include one Sentinel squadron.

Squad: One Officer and four Guardsmen. The Officer's price includes the four Guardsmen.

Equipment: lasgun.

Options:
- Any model: replace lasgun with laspistol, close combat weapon (free)
- Up to 4 models: one of: flamer +6; meltagun +15; plasma gun +15; grenade launcher +15
- Up to 2 models: one of: heavy bolter +10; missile launcher +15; lascannon +20; autocannon +15; mortar +15
- Whole squad: add frag grenades (+5 pts)
- Up to 1 model: becomes Veteran Sergeant (+10 pts)
- Officer: may take items from the Armoury
- Up to 1 model: becomes Standard Bearer with company standard (+10 pts). The regimental standard needs a Colonel in command
- Up to 1 model: becomes Medic with medi pack (+10 pts)
- Up to 1 model: add comm link (+15 pts)

Transport: chimera.

- The Officer and the Veteran Sergeant are upgrade characters, part of the squad. Both may use the Armoury.
- The first Commissar in the army must join this squad (ig3.advisors).
- Nork Deddog, if taken, is an extra member of this squad (nork-deddog).
- A comm-link costs 15 points here, 10 in a Command Section and 5 in other squads.
- Special weapons cost roughly double here what they cost in an Infantry Platoon (flamer 6, others 15).

### Anti-tank Support Squad (Codex Imperial Guard 1999) (0-2) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Heavy weapon squad. Bought only as part of the Command Platoon (0-2 of this type, 0-5 in all); never a choice by itself.

Squad: Six Guardsmen forming three heavy weapon teams. 35 points plus the three heavy weapons.

Equipment: lasgun.

Options:
- crews 3, models_per_crew 2: one of: missile launcher +20; lascannon +30. Compulsory: each of the three teams takes one, priced per team
- Up to 1 model: add comm link (+5 pts)

- Cheapest legal squad: 35 + 3 x 20 = 95 points.

### Fire Support Squad (Codex Imperial Guard 1999) (0-2) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Heavy weapon squad. Bought only as part of the Command Platoon (0-2 of this type, 0-5 in all); never a choice by itself.

Squad: Six Guardsmen forming three heavy weapon teams. 35 points plus the three heavy weapons.

Equipment: lasgun.

Options:
- crews 3, models_per_crew 2: one of: heavy bolter +15; autocannon +25. Compulsory: each of the three teams takes one, priced per team
- Up to 1 model: add comm link (+5 pts)

- Cheapest legal squad: 35 + 3 x 15 = 80 points.

### Mortar Support Squad (Codex Imperial Guard 1999) (0-2) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Heavy weapon squad. Bought only as part of the Command Platoon (0-2 of this type, 0-5 in all); never a choice by itself.

Squad: Six Guardsmen forming three heavy weapon teams. 95 points for the squad.

Equipment: lasgun, mortar.

Options:
- Up to 1 model: add comm link (+5 pts)

### Commissar (Codex Imperial Guard 1999) (0-5) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Commissar | 40 | 4 | 4 | 3 | 3 | 2 | 4 | 3 | 10 | 5+ |

Squad: Each Commissar is bought singly and joins a separate unit.

Equipment: laspistol, close combat weapon.

Options:
- Whole squad: may take items from the Armoury

- Up to five in the army. They are not HQ choices and come on top of the normal HQ allowance.
- A Commissar assigned to a Rough Rider Sergeant rides a mount at no extra cost.
- He may buy a holy relic (one per army).

### Lord Commander Solar Macharius (0-1) (p. 22)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Macharius | 173 | D3+2 | 4 | 3 | 3 | 4 | 4 | D3+1 | 10 | 4+ |

Equipment: bolt pistol, power weapon, master crafted weapon, carapace armour, trademark item, helm of macharius.

**Commanding Presence.** Any Imperial Guard unit within 12" of Macharius takes Morale checks and Pinning tests on his Leadership of 10.

**Ferocious Charge.** When he charges, Macharius gains +D3 Attacks in place of the usual +1.

**Old War Wounds.** His Weapon Skill (D3+2) and Attacks (D3+1) are rolled once at the start of the battle.

**Master Strategist.** If Macharius is in the army, its player may choose to take the first turn in any mission where that would normally be decided at random.

- Counts as one of the army's HQ choices. The army still takes its Command Platoon; Macharius is the senior officer on the field (ig3.call.macharius-and-command-platoon).
- He is an independent character.
- The Helm of Macharius gives a 3+ invulnerable save.

### Commissar Yarrick (Codex Imperial Guard 1999) (0-1) (p. 24)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Yarrick | 171 | 4 | 4 | 3 | 4 | 3 | 4 | 3 | 10 | 4+ |

Equipment: storm bolter, laspistol, master crafted weapon, carapace armour, force field, bale eye, battle claw.

**Force Field.** Each time Yarrick is hit, roll a D6 and subtract it from the Strength of the attack. At 0 or less the attack is stopped outright.
- No effect on attacks that do not use Strength to cause damage.

**Bale Eye.** When Yarrick attacks in close combat the Bale Eye also strikes, causing one automatic Strength 4 hit on top of his normal attacks.

**Independent Character (Yarrick).** Yarrick is an independent character, not an Advisor. He is not assigned to an Officer or Sergeant and never executes anyone in a squad he joins.

**Fearless (Yarrick).** Yarrick never takes Morale checks or Pinning tests, and any unit he joins gains the same immunity.
- Close to the core Fearless rule, which is the definitive wording for 4th edition play.

**Iron Will.** When Yarrick loses his last Wound, even to an attack that kills outright, lay him on his side instead of removing him. At the start of the next Imperial Guard turn roll a D6 - on 4+ he stands up with 1 Wound, on 1-3 he is removed as a casualty.

- Counts as one of the army's HQ choices. Other Commissars may be taken as normal.

### Nork Deddog (0-1) (p. 25)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Nork Deddog | 55 | 5 | 4 | 5 | 4 | 3 | 4 | 2 | 9 | 4+ |

Equipment: ripper gun, frag grenades, carapace armour.

**Very Loyal.** While his commander lives, Nork must stay within 2" of him whenever that is possible.

**Bodyguard.** While Nork is within 2" of his commander, any shooting hit on the commander may be taken on Nork instead.
- In the Assault phase, after models have moved and before any combat is fought, the two may swap places if within 2" of each other. Each then fights the other's opponents.

- No minimum army size is printed for Nork.
- The book does not say whether he counts as two models in a Chimera, as ordinary Ogryns do.

## Elites

### Hardened Veterans (Codex Imperial Guard 1999) (0-1) (p. 14)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Veteran Trooper | 10 | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 8 | 5+ |
| Veteran Sergeant | 20 | 3 | 4 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Veteran Officer | +45 | 4 | 4 | 3 | 3 | 3 | 4 | 3 | 9 | 5+ |

Squad: Veteran Sergeant and 4-9 Veteran Troopers, plus an optional Veteran Officer.

Equipment: lasgun, frag grenades; Veteran Officer: lasgun.

Options:
- Any model: one of: autogun; close combat weapon and laspistol +1; close combat weapon and autopistol +1; shotgun +1; needle sniper rifle +5. Each model may take one of these in addition to, or instead of, his lasgun
- Up to 3 models: one of: flamer +6; bolter +2; plasma pistol +10; meltagun +15; plasma gun +15; grenade launcher +15
- Up to 2 models: one of: heavy bolter +12; missile launcher +18; lascannon +23; autocannon +18; mortar +15
- Whole squad: add krak grenades (+2 pts per model)
- Up to 1 model: add comm link (+5 pts)
- Veteran Sergeant: may take items from the Armoury
- Up to 1 model: veteran officer (+45 pts). Armed with a lasgun, or a laspistol and close combat weapon
- Veteran Officer: replace lasgun with laspistol, close combat weapon (free). requires option veteran-officer

Transport: chimera.

- The squad always has two Battle Honours, Hardened Fighters and Steadfast. Their effects are in the 3rd edition rulebook, not in this codex (ig3.battle-honours is a placeholder).
- The Veteran Sergeant may buy Armoury items normally reserved for Officers.
- Commissars may not join this unit.
- Heavy weapons cost more here than in an Infantry squad (heavy bolter 12, missile launcher and autocannon 18, lascannon 23).
- 'Up to three models' for special weapons is not limited to Veteran Troopers in the text, though p. 4 keeps weapon options for ordinary troopers.

### Storm Troopers (Codex Imperial Guard 1999) (p. 15)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Storm Trooper | 12 | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 8 | 4+ |
| Veteran Sergeant | 22 | 3 | 4 | 3 | 3 | 1 | 3 | 2 | 8 | 4+ |

Squad: Veteran Sergeant and nine Storm Troopers (fixed size, 130 points).

Equipment: hellgun, frag grenades, carapace armour, targeter.

Options:
- Any model: replace hellgun with hellpistol, close combat weapon (free)
- Up to 2 models: one of: flamer +5; meltagun +10; plasma gun +10; grenade launcher +10
- Whole squad: add krak grenades (+20 pts)
- Up to 1 model: add comm link (+5 pts)
- Veteran Sergeant: may take items from the Armoury

Transport: chimera.

**Deep Strike (Storm Troopers).** Up to one Storm Trooper unit may arrive by Deep Strike when the mission uses that rule. A squad with a Chimera may not.

- Infiltrates only when the mission allows it and the squad has no Chimera, which matches the core rule.
- No 0-1 limit is printed for Storm Troopers in this book.

### Ogryns (Codex Imperial Guard 1999) (p. 15)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ogryn | 30 | 4 | 3 | 5 | 4 | 3 | 3 | 2 | 8 | 5+ |

Squad: 3-5 Ogryns.

Equipment: ripper gun, close combat weapon.

Options:
- Any model: replace ripper gun with ogryn close combat weapon (free)

Transport: chimera.

**It's dark in dere!.** Ogryns will only board a Chimera if an Officer or a Commissar is within 12" of at least one of them when they embark.
- They may start the game already mounted with no Officer or Commissar nearby.
- They may always disembark freely.

### Ratling Squad (Codex Imperial Guard 1999) (0-1) (p. 16)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ratling Sniper | 11 | 2 | 4 | 2 | 2 | 1 | 4 | 1 | 6 | 5+ |

Squad: 3-10 Ratling Snipers.

Equipment: sniper rifle.

- Infiltrate only where the mission allows it, otherwise they deploy with the rest of the army; this matches the core rule.

### Colonel Schaeffer's Last Chancers (Codex Imperial Guard 1999) (0-1) (p. 26)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Schaeffer | 0 | 4 | 4 | 3 | 4 | 3 | 4 | 3 | 9 | 4+ |
| Last Chancer | 0 | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 8 | 5+ |

Squad: Colonel Schaeffer and his eleven Last Chancers, 291 points for the squad.

Equipment: laspistol, frag grenades, krak grenades.

Transport: chimera.

**Single Unit.** Schaeffer and the Last Chancers are one unit, and the Colonel may never leave it.

**Harsh Discipline.** While Schaeffer is alive the squad automatically passes every Morale check and Pinning test it has to take.

**Combat Master.** Enemies subtract 1 from their dice rolls to hit Schaeffer. The rule describes him as a master of close combat.

- The squad has the Hardened Fighters and Steadfast Battle Honours, whose effects are not printed in this book (ig3.battle-honours is a placeholder).
- The book does not say whether Ox's heavy bolter and Rocket Girl's missile launcher follow the two-man team rule; Fingers is described as carrying the missiles.
- In the later printing the Last Chancers are a buildable HQ choice; here they are one fixed 12-model Elites squad.

## Troops

### Infantry Platoon (Codex Imperial Guard 1999) (p. 16)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Lieutenant | 35+ | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Veteran Sergeant | +10 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

One Troops choice made of this Command Section plus 2-5 Infantry squads.

Squad: Command Section: Lieutenant and four Guardsmen. His price includes the four Guardsmen.

Equipment: lasgun.

Options:
- Any model: replace lasgun with laspistol, close combat weapon (free)
- Up to 2 models: one of: flamer +3; meltagun +8; plasma gun +8; grenade launcher +8
- Up to 2 models: one of: heavy bolter +10; missile launcher +15; lascannon +20; autocannon +15; mortar +15
- Up to 1 model: add comm link (+10 pts)
- Whole squad: add frag grenades (+5 pts)
- Up to 1 model: becomes Veteran Sergeant (+10 pts)
- Lieutenant: may take items from the Armoury

Transport: chimera.

- Smallest platoon: 35 + 2 x 60 = 155 points for 25 models.
- Each Infantry Platoon in the army allows one Armoured Fist squad.
- The special weapon limit is printed as 'up to two models'; it is encoded for Guardsmen (ig3.upgrades-go-to-troopers).
- After the Command HQ, Commissars are assigned to Lieutenants (ig3.advisors).

### Infantry Squad (Codex Imperial Guard 1999) (p. 17)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Sergeant | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +10 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Bought only as part of an Infantry Platoon (2-5 squads); never a choice by itself.

Squad: Sergeant and nine Guardsmen. 60 points, or 70 led by a Veteran Sergeant, plus weapons and upgrades.

Equipment: lasgun.

Options:
- Sergeant: replace lasgun with laspistol, close combat weapon (free)
- Up to 1 model: one of: flamer +3; meltagun +8; plasma gun +8; grenade launcher +8
- Up to 2 models: one of: heavy bolter +10; missile launcher +15; lascannon +20; autocannon +15; mortar +15
- Whole squad: add frag grenades (+10 pts)
- Up to 1 model: add comm link (+5 pts)
- Sergeant: becomes Veteran Sergeant (+10 pts)

- No transport option.
- Only a Veteran Sergeant may use the Armoury; an ordinary Sergeant may not.

### Armoured Fist Squad (Codex Imperial Guard 1999) (p. 17)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 6 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +10 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Each Armoured Fist squad is a separate Troops choice.

Squad: Sergeant and nine Guardsmen at 6 points each (the Sergeant uses the Guardsman profile), plus the compulsory Chimera.

Equipment: lasgun.

Options:
- Sergeant: replace lasgun with laspistol, close combat weapon (free)
- Up to 1 model: one of: flamer +3; meltagun +8; plasma gun +8; grenade launcher +8
- Up to 2 models: one of: heavy bolter +10; missile launcher +15; lascannon +20; autocannon +15; mortar +15
- Whole squad: add frag grenades (+10 pts)
- Up to 1 model: add comm link (+5 pts)
- Sergeant: becomes Veteran Sergeant (+10 pts)

Transport: chimera.

- The squad must be mounted in a Chimera, so its real minimum price is 60 + 70 + 10 for the compulsory turret weapon = 140 points.
- Same options and prices as an Infantry squad.

## Fast Attack

### Hellhound (Codex Imperial Guard 1999) (p. 18)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 70 | 12 | 10 | 10 | 3 | tank |

Crew: Imperial Guard.

Equipment: inferno cannon, heavy bolter.

Options:
- vehicle upgrades: camo netting, extra armour, pintle storm bolter, rough terrain modification, searchlight, track guards, smoke launchers

**Inferno Cannon.** A squad that takes any casualties from the Inferno cannon must at once make a fall back move, as though it had failed a Morale check.
- Units that ignore Morale checks ignore this.
- The unit is not broken and does not need to regroup at the start of its next turn.
- If it also lost 25% it takes the Morale check as usual, and still makes this fall back move if it passes.
- Profile: Template, Strength 6, AP 4, Heavy 1.

**Move 'n Shoot.** A Hellhound that moves more than 6" may still fire in the Shooting phase, but only the Inferno cannon, and only out of a side or rear facing.

**Fuel Tanks.** Every glancing hit on a Hellhound is treated as a penetrating hit.

- This book's Hellhound is much cheaper and lighter than the later printing's (70 points, side armour 10, template-range cannon).

### Sentinel Squadron (Codex Imperial Guard 1999) (p. 18)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 35 | 10 | 10 | 10 | 3 | 3 | 5 | 3 | 1 | walker, open-topped |

Crew: One Imperial Guardsman.

Squad: 1-3 Sentinels.

Options:
- Any model: one of: multi laser +10; heavy flamer +5; lascannon +20. Each Sentinel must take one
- vehicle upgrades: armoured crew compartment, camo netting, extra armour, hunter killer missile, improved comms, rough terrain modification, searchlight, smoke launchers

- Chapter Approved 2003 correction to Codex Armageddon (p. 91, reprinted 2004): Sentinels in any Imperial Guard force may be armed with a heavy flamer +5, multi-laser +10 or lascannon +20. This codex as printed has only the multi-laser and the heavy flamer; Codex Armageddon (p. 28) as printed gives the lascannon to Sentinels 'in any Armageddon force'.
- Scouts as the core rule: Sentinels deploy at the start even where the mission would hold them back, and after both sides deploy they make a free normal move before the first turn.
- The codex adds that Sentinels deployed this way do not count against a scenario's limit on the number of units deployed.

### Rough Rider Squadron (Codex Imperial Guard 1999) (p. 19)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Rough Rider | 9 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +10 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Squad: Sergeant and 4-9 Rough Riders. The Sergeant uses the Rough Rider profile and price (ig3.call.sergeant-price).

Equipment: close combat weapon, laspistol.

Options:
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add hunting lance (+3 pts per model)
- Any model: add lasgun (+1 pts per model). In addition to the model's other weapons
- Up to 1 model: add comm link (+5 pts)
- Up to 1 model: one of: flamer +5; meltagun +10; plasma gun +8; grenade launcher +8
- Sergeant: becomes Veteran Sergeant (+10 pts)

**Hunting Lance.** A one-use weapon that must be used in the first round of the first close combat the squad fights. The model makes a single attack at +2 Strength that ignores armour saves, and its Initiative is doubled if it charged.
- The single attack replaces the model's Attacks value and every bonus it would normally get.
- It cannot be combined with any other weapon, and gives no benefit for carrying another close combat weapon.
- After that round the lance is spent and the riders fight with their other weapons.

**Trot.** Declared in the Movement phase before the unit moves. The squad moves up to 9" but may then charge only 9" in the Assault phase.
- While trotting they may shoot only pistols and may not enter or cross difficult terrain.
- Written for the 3rd edition cavalry rules (ig3.call.fourth-edition-movement).

- Frag grenades and hunting lances are bought for the whole squad, per model.
- The special weapon prices are printed unevenly (flamer 5, meltagun 10, plasma gun 8, grenade launcher 8); checked at 260 dpi.
- A Commissar attached to the Sergeant is mounted for free.

## Heavy Support

### Leman Russ Battle Tank (Codex Imperial Guard 1999) (p. 19)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 140 | 14 | 12 | 10 | 3 | tank |

Crew: Imperial Guard.

Equipment: battle cannon.

Options:
- one of: lascannon +15; heavy bolter +5
- one of: sponson heavy bolters +10; sponson heavy flamers +10. Price is for the pair
- vehicle upgrades: camo netting, crew escape mechanism, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, rough terrain modification, searchlight, track guards, smoke launchers

### Leman Russ Vanquisher (Codex Imperial Guard 1999) (0-1) (p. 20)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 175 | 14 | 12 | 10 | 3 | tank |

Crew: Imperial Guard.

Equipment: battle cannon, co axial storm bolter.

Options:
- one of: lascannon +15; heavy bolter +5
- one of: sponson heavy bolters +10; sponson heavy flamers +10. Price is for the pair
- vehicle upgrades: camo netting, crew escape mechanism, extra armour, hunter killer missile, improved comms, mine sweeper, rough terrain modification, searchlight, track guards, smoke launchers
- veteran crew (+20 pts)

**Vanquisher Battle Cannon.** The cannon may fire an Anti-Tank shell in place of a normal round, declared before firing. It has range 72" and Strength 8, uses no blast template and rolls to hit with the crew's BS 3.
- On a hit, roll two D6 and add them together for armour penetration.
- AP is not stated for the shell (ig3.call.vanquisher-at-shell-ap).

**Veterans (Vanquisher crew).** For +20 points the crew are Veterans and have one Battle Honour, rolled at the start of each battle on the Vehicle Battle Honours table of the 3rd edition rulebook.

- No separate pintle storm bolter upgrade; the co-axial one fills that place.

### Leman Russ Exterminator (Codex Imperial Guard 1999) (p. 20)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 120 | 14 | 12 | 10 | 3 | tank |

Crew: Imperial Guard.

Equipment: twin linked autocannon.

Options:
- one of: lascannon +15; heavy bolter +5
- sponson heavy bolters +10. Price is for the pair. Heavy bolters are the only sponson choice
- vehicle upgrades: camo netting, crew escape mechanism, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, rough terrain modification, searchlight, track guards, smoke launchers

### Leman Russ Demolisher (Codex Imperial Guard 1999) (p. 21)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 150 | 14 | 13 | 11 | 3 | tank |

Crew: Imperial Guard.

Equipment: demolisher cannon.

Options:
- one of: lascannon +15; heavy bolter +5
- one of: sponson heavy bolters +10; sponson multi meltas +30; sponson plasma cannons +20; sponson heavy flamers +10. Price is for the pair
- vehicle upgrades: camo netting, crew escape mechanism, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, rough terrain modification, searchlight, track guards, smoke launchers

### Basilisk (Codex Imperial Guard 1999) (p. 21)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 100 | 12 | 10 | 10 | 3 | tank, open-topped |

Crew: Imperial Guard.

Equipment: earthshaker, heavy bolter.

Options:
- indirect fire (+25 pts)
- vehicle upgrades: armoured crew compartment, camo netting, extra armour, hunter killer missile, improved comms, pintle storm bolter, rough terrain modification, searchlight, track guards, smoke launchers

**Indirect Fire.** For +25 points the Earthshaker may fire at targets it cannot see. Fired that way it keeps its profile but becomes a barrage (Guess range) weapon with a range of 36" to 240".
- The smallest guess allowed for indirect fire is 36".

### Griffon (Codex Imperial Guard 1999) (p. 21)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 75 | 12 | 10 | 10 | 3 | tank, open-topped |

Crew: Imperial Guard.

Equipment: griffon mortar, heavy bolter.

Options:
- add siege shells (+5 pts)
- vehicle upgrades: armoured crew compartment, camo netting, extra armour, hunter killer missile, improved comms, pintle storm bolter, rough terrain modification, searchlight, track guards, smoke launchers

**Siege Shells.** For +5 points the Griffon may fire a siege shell in place of a normal round. It uses the small Blast marker but is ordnance in every other way.
- Against bunkers it rolls 2D6+5 for armour penetration, in place of the usual two D6 picking the highest.
- Under the rulebook's building rules it affects models inside a building on 4+, not 6.
- The bunker and building rules referred to are the 3rd edition rulebook's.

## Transport

### Chimera (Codex Imperial Guard 1999) (p. 17)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 70 | 12 | 10 | 10 | 3 | tank |

Crew: Imperial Guard; Transport: 12.

Options:
- one of: multi laser +10; heavy flamer +10; heavy bolter +10
- one of: heavy bolter +5; heavy flamer +5. Optional: the entry says it 'may also have' a hull weapon
- vehicle upgrades: camo netting, extra armour, hunter killer missile, improved comms, pintle storm bolter, rough terrain modification, searchlight, track guards, smoke launchers

- Carries up to twelve models. Ogryns and models in Terminator armour count as two each.
- Units that may buy one are command-platoon (the Command HQ), infantry-platoon (the Command Section), hardened-veterans, storm-troopers, ogryns, armoured-fist-squad (compulsory) and last-chancers.
- No mine sweeper or crew escape mechanism for a Chimera in this book.

## Armoury

**Single handed weapons:** Bolt pistol 3; Close combat weapon 1; Hellpistol 2; Laspistol 1; Plasma pistol 10; Power fist 15; Power weapon 10.

**Two handed weapons:** Bolter 2; Combi-weapon (bolter-flamer) 10; Combi-weapon (bolter-grenade launcher) 10; Combi-weapon (bolter-meltagun) 15; Combi-weapon (bolter-plasma gun) 15; Lasgun 1; Shotgun 1; Storm bolter 5.

**Wargear:** Bionics 5; Carapace armour 5; Frag grenades 1; Holy relic 30; Krak grenades 2; Master-crafted weapon 15; Melta bombs 5; Refractor field 15; Regimental standard 20; Surveyor 2; Targeter 1; Trademark item 5.

**Vehicle upgrades:** Armoured crew compartment 20; Camo netting 1; Crew escape mechanism 10; Extra armour 5; Hunter-killer missile 10; Improved comms 20; Mine sweeper 5; Pintle storm bolter 10; Rough terrain modification 5; Searchlight 1; Smoke launchers 3; Track guards 10.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Autocannon | 48" | 7 | 4 | Heavy 2 |
| Boltgun | 24" | 4 | 5 | Rapid Fire |
| Bolt pistol | 12" | 4 | 5 | Pistol |
| Flamer | Template | 4 | 5 | Assault 1, Template |
| Grenade launcher (Frag) | 24" | 3 | 6 | Assault 1, Blast |
| Grenade launcher (Krak) | 24" | 6 | 4 | Assault 1 |
| Heavy bolter | 36" | 5 | 4 | Heavy 3 |
| Heavy flamer | Template | 5 | 4 | Assault 1, Template |
| Hellpistol | 12" | 3 | 5 | Pistol |
| Hellgun | 24" | 3 | 5 | Rapid Fire |
| Inferno cannon | Template | 6 | 4 | Heavy 1, Template |
| Lasgun | 24" | 3 | - | Rapid Fire |
| Autogun | 24" | 3 | - | Rapid Fire |
| Laspistol | 12" | 3 | - | Pistol |
| Autopistol | 12" | 3 | - | Pistol |
| Lascannon | 48" | 9 | 2 | Heavy 1 |
| Meltagun | 12" | 8 | 1 | Assault 1, Melta |
| Missile launcher (Frag) | 48" | 4 | 6 | Heavy 1, Blast |
| Missile launcher (Krak) | 48" | 8 | 3 | Heavy 1 |
| Mortar | G48 | 4 | 6 | Heavy 1, Blast, Barrage |
| Multi-laser | 36" | 6 | 6 | Heavy 3 |
| Multi-melta | 24" | 8 | 1 | Heavy 1, Melta |
| Plasma cannon | 36" | 7 | 2 | Heavy 1, Blast, Gets hot |
| Plasma gun | 24" | 7 | 2 | Rapid Fire, Gets hot |
| Plasma pistol | 12" | 7 | 2 | Pistol, Gets hot |
| Ripper gun | 12" | 4 | 6 | Assault 2 |
| Shotgun | 12" | 3 | - | Assault 2 |
| Sniper rifle | 36" | X | 6 | Heavy 1, Sniper, Pinning |
| Storm bolter | 24" | 4 | 5 | Assault 2 |
| Battle cannon | 72" | 8 | 3 | Ordnance 1/Blast, Ordnance, Large blast |
| Demolisher cannon | 24" | 10 | 2 | Ordnance 1/Blast, Ordnance, Large blast |
| Earthshaker | 120" | 9 | 3 | Ordnance 1/Blast, Ordnance, Large blast |
| Griffon mortar | G12-48 | 6 | 4 | Ordnance 1/Blast, Ordnance, Large blast, Ordnance barrage |

## Wargear

- **Bionics** (p. 8): When the model is killed, lay it on its side instead of removing it. At the start of the next turn roll a D6: on a 6 it stands up again with 1 Wound, on anything else it is removed.
- **Carapace armour** (p. 8): The model's armour save becomes 4+.
- **Combi-weapons** (p. 8): A bolter joined to a second weapon. Each Shooting phase the model fires one or the other, never both. The bolter may fire every turn; the second weapon only once per battle.
- **Comm-link** (p. 8): If a Command HQ or Command Section has a comm-link, one squad per turn that also has one may use that Officer's Leadership wherever it is on the table, with no need to be within 12".
- **Hellguns and hellpistols** (p. 8): Las weapons of the matching type (lasgun or laspistol) with AP 5 instead of no AP.
- **Holy relic** (p. 8): Once per battle the bearer may reveal it, in either player's turn, provided he does not move in that turn. Every Imperial Guardsman within 2D6" gains +1 Attack for the rest of the turn.
- **Master-crafted weapon** (p. 8): Upgrade to a weapon the model already carries: one failed roll to hit per turn may be re-rolled. Grenades cannot be master-crafted.
- **Medi-pack** (p. 8): A unit with a medic ignores the first failed saving throw it rolls each turn. The book also calls it a Narthecium.
- **Ogryn close combat weapon** (p. 8): A huge club that adds +1 to the Ogryn's Strength in close combat.
- **Power weapon** (p. 8): Ignores armour saves.
- **Refractor field** (p. 8): 5+ invulnerable save, usable instead of the armour save.
- **Regimental standard** (p. 8): Works as a company standard and also adds +1 to the Imperial Guard's combat result in any assault within 6" of it.
- **Surveyor** (p. 8-9): If enemy infiltrators set up within 4D6" of the bearer, he takes a free shot at them before the battle begins. If he is part of a unit the whole unit shoots. The shots can make the infiltrators fall back.
- **Targeter** (p. 9): The model may measure the range to a target before choosing what to shoot at in the Shooting phase. In a turn in which a targeter is used, Guess-range weapons may not fire.
- **Trademark item** (p. 9): A unit led by a character carrying one may re-roll failed Morale checks and Pinning tests. If that character is killed the unit must pass a Morale check or fall back.
- **Frag grenades** (p. 7): No codex entry; as the core rules.
- **Krak grenades** (p. 7): No codex entry; as the core rules.
- **Melta bombs** (p. 7): No codex entry; as the core rules.
- **Power fist** (p. 7): No codex entry; as the core rules.

### Vehicle upgrades

- **Armoured crew compartment** (p. 9): For open-topped vehicles only: the vehicle no longer counts as open-topped.
- **Camo netting** (p. 9): In scenarios with hidden set-up the vehicle may be set up hidden anywhere in its deployment zone, not only in or behind suitable terrain.
- **Crew escape mechanism** (p. 9): When the vehicle is destroyed, D3 crew survive and are placed within 2" of it as a small unit. Each has a Guardsman's profile and a lasgun or laspistol.
- **Extra armour** (p. 9): Crew Stunned results count as Crew Shaken.
- **Hunter-killer missile** (p. 9): A krak missile with unlimited range, usable once per battle. Rolls to hit and to wound or penetrate as normal.
- **Improved comms** (p. 9): The Imperial Guard player may re-roll one Reserves roll per turn, and may re-roll the dice that checks whether a preliminary bombardment hits an enemy unit or obstacle. One vehicle in the army only.
- **Mine sweeper** (p. 9): The vehicle enters minefields without being attacked, and any minefield it moves across is cleared and removed.
- **Pintle storm bolter** (p. 9): An extra storm bolter fired in addition to the weapons the vehicle may otherwise fire, so a vehicle that moved may fire one weapon and the storm bolter.
- **Rough terrain modification** (p. 9): Re-roll a failed Difficult Terrain test, provided the vehicle moves no more than 6" that turn.
- **Searchlight** (p. 9): Under night fighting, one enemy unit spotted by the vehicle may be fired on by any other Imperial Guard unit with range and a line of fire. In return, any enemy unit may fire at the vehicle in its next turn.
- **Smoke launchers** (p. 9): Once per game, after moving. Matches the core rule: no firing that turn, and penetrating hits in the enemy's next Shooting phase count as glancing.
- **Track guards** (p. 9): On a D6 roll of 4+ an Immobilised result is treated as Crew Stunned instead.

### Unit equipment

- **Company standard** (p. 12): The Command HQ's Standard Bearer: Imperial Guard units with a model within 12" of him may re-roll failed Morale checks. The book names no item; the id is the later printing's company standard.
- **Hunting lance** (p. 19): See the Rough Rider squadron entry.
- **Needle sniper rifle** (p. 14, 26): Carried by Hardened Veterans (one per squad) and by the Last Chancer 'Scope'.
- **Autogun** (p. 7, 14): Shares the lasgun's line in the summary.
- **Autopistol** (p. 7, 14): Shares the laspistol's line in the summary.
- **Co-axial storm bolter** (p. 20): Fitted to the Vanquisher's turret; counts as a pintle storm bolter.
- **Siege shells** (p. 21): See the Griffon entry.
- **Helm of Macharius** (p. 22): 3+ invulnerable save.
- **Force field** (p. 24): See Commissar Yarrick.
- **Bale Eye** (p. 24): See Commissar Yarrick.
- **Battle claw** (p. 24): Yarrick's claw: counts as a power fist.
- **Mono-filament knife** (p. 26): Carried by the Last Chancer 'Shiv': counts as a power weapon.

## Psychic powers

- This list has no psykers. No unit, character or Armoury item in the book grants a psychic power.


