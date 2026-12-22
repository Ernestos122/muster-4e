# Tau Empire: Codex Tau Empire

A period army list for play under the 4th edition rules. Source: codex-tau-empire. Strategy Rating 1. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**1+ choices** (p. 32). Entries printed with "1+" are compulsory. Every Tau army has at least one Commander and at least one Fire Warrior team.
- Commander Shadowsun counts as the compulsory Commander.
- An Ethereal's Honour Guard does not count as the compulsory Fire Warrior team.
- In an army led by Commander Farsight, Crisis battlesuit teams are also a 1+ choice (see tau.breakaway-faction).

**Team characters and upgrades** (p. 24). Where an entry lets one team member be upgraded to a character, any upgrades the team is allowed for some of its models go to ordinary members and not to the character, unless the entry says otherwise.
- The Stealth team entry is an exception - its fusion blasters may go to the team leader.

**Sentries** (p. 24). In missions that call for sentries the Tau player fields either 6 Gun Drones or 8 Kroot.

**Experience** (p. 24). In campaigns that track experience, Tau units earn it in the normal way, with two exceptions for drones.
- Drone squadrons never gain experience.
- The deduction for ending below 50% applies only if the unit lost more than half of its non-drone models.

**Markerlight** (p. 29). A markerlight is fired as a weapon (36", Heavy 1, no Strength or AP). Each hit puts a counter on the target unit, and Tau units that fire at that unit later in the same Shooting phase can spend counters for bonuses.
- Counters disappear at the end of the current Tau Shooting phase if they have not been spent.
- Tau units may spend them. Vespid may too, as long as their Strain Leader is alive.
- Each counter spent buys one effect for the firing unit; effects can be combined.
- Seeker missile: one vehicle fires a single seeker missile at the marked unit at Ballistic Skill 5.
- Accuracy: +1 Ballistic Skill for the firing unit against the marked unit. Stackable, to a maximum of BS 5.
- Target priority: the firing unit passes its Target Priority test automatically. Declare before testing.
- Night Fighting: the firing unit ignores the Night Fighting rule against the marked unit.
- Pinning: -1 Leadership on any Pinning test the firing unit's shooting forces on the marked unit. Stackable.
- Cover: -1 to the marked unit's cover saves against the firing unit's shooting. Stackable.
- Say which counters are being spent before rolling to hit. A counter is only removed once the to-hit rolls have been made, so it is kept if the unit ends up unable to fire at the marked unit.
- A markerlight shot never benefits from other markerlight counters.
- An ordinary markerlight does not help the unit that carries it; a networked markerlight does (see wargear networked-markerlight).

**Drones** (p. 31). Drones bought through a drone controller are extra models in their controller's unit. Profiles are in wargear.yaml.
- They count as unit members for the 25% casualties Morale check, for being strong enough to hold an objective, and for the below-50% Victory Points check.
- They must stay in coherency with the controller's unit.
- An independent character and his drones form a unit, and that unit may still join another unit.
- If the model with the controller is killed, his drones are removed at the end of that Shooting or Assault phase.
- A drone's unit type is the same as its owner's. Gun Drones acting on their own are jump infantry with jet packs.
- Gun Drones carried by a vehicle, or by all the Piranhas of one team, must all detach at the same time and then form one unit.
- The Leadership printed for Gun Drones is used only when they act as an independent squadron.

**XV8 Crisis battlesuit** (p. 27). The wearer is jump infantry using the jet pack rules, has Acute Senses, and may Deep Strike (with any drones) when the mission allows it.
- No extra 6" Assault phase move on the turn it arrives by Deep Strike.
- Fires Rapid Fire weapons as if it had not moved.
- Heavy weapons still require the wearer to stay stationary.

**Stealth armour** (p. 27). The wearer is jump infantry using the jet pack rules, has Acute Senses, and may Deep Strike (with any drones) when the mission allows it. The suit has a built-in stealth field generator.
- No extra 6" Assault phase move on the turn it arrives by Deep Strike.

**XV88 Broadside battlesuit** (p. 27). The wearer has Acute Senses and fires Rapid Fire weapons as if it had not moved. It has no jet pack and moves as infantry.
- Heavy weapons still require the wearer to stay stationary.

## HQ

### Commander (1+) (p. 32)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shas'o | 75 | 4 | 5 | 5 | 4 | 4 | 3 | 4 | 10 | 3+ |
| Shas'el | 50 | 3 | 4 | 5 | 4 | 3 | 3 | 3 | 9 | 3+ |

Equipment: xv8 crisis battlesuit.

Options:
- Whole squad: must fill three hard points with battlesuit weapon systems and/or support systems (twin-linked weapon = 2 hard points); Special Issue items allowed
- Whole squad: may take up to 100 points from the Battlesuit Wargear list, including Special Issue items
- may lead a crisis bodyguard team

- Independent character unless he has a Bodyguard; with a Bodyguard he is part of that unit.
- A Commander with drones may still join other units as an independent character.
- Commander and Bodyguard together are one HQ choice.

### XV8 Crisis Battlesuit Bodyguard Team (p. 32)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shas'vre | 35 | 3 | 3 | 5 | 4 | 2 | 3 | 2 | 8 | 3+ |

0-1 team per Commander; never taken on its own. Counts as part of the Commander's HQ choice.

Squad: 1-2 Shas'vre.

Equipment: xv8 crisis battlesuit.

Options:
- Any model: must fill three hard points with battlesuit weapon systems and/or support systems (twin-linked weapon = 2 hard points); Special Issue items allowed
- Any model: may take up to 100 points from the Battlesuit Wargear list, including Special Issue items

- Commander Farsight's Bodyguard is 1-7 models instead of 1-2 (see units-special-characters.yaml).

### Ethereal (p. 33)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ethereal | 50 | 4 | 3 | 3 | 3 | 2 | 3 | 3 | 10 | - |

Equipment: symbols of office.

Options:
- Whole squad: replace symbols of office with honour blade (+10 pts)
- Whole squad: may take up to 100 points from the Infantry Wargear list
- may lead a ethereal honour guard

**Inspiring Presence.** The Ethereal, and every Tau unit that can draw a line of sight to him, may re-roll any Morale check. A Tau unit he joins is Fearless.
- Kroot, Vespid and drones get no benefit.
- A passed check may be re-rolled too. The second result stands.
- Under Night Fighting, roll to see whether the unit can see him.

**Price of Failure.** If a friendly Ethereal is killed, every Tau unit on the table takes a Morale check at the start of its next turn, unless it is in close combat or falling back.
- Kroot, Vespid and drones are not affected.
- Every Tau model in a unit that took the test has Preferred Enemy against the whole enemy army for the rest of the game, pass or fail.

- Independent character unless he has an Honour Guard; with an Honour Guard he is part of that unit.
- An Ethereal with drones may still join friendly units.
- The honour blade swap is printed in the entry; the Infantry Armoury lists the same blade at the same 10 points (Ethereal only).

### Ethereal's Honour Guard (p. 33)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Veteran Shas'la | 12 | 2 | 4 | 3 | 3 | 1 | 2 | 1 | 7 | 4+ |
| Veteran Shas'ui | +10 | 2 | 4 | 3 | 3 | 1 | 2 | 2 | 8 | 4+ |

Veteran Fire Warrior team bought for an Ethereal. Chosen like a Fire Warrior team but uses no Force Organisation slot and does not count as the compulsory Fire Warrior team.

Squad: 6-12 Veteran Fire Warriors.

Equipment: pulse rifle.

Options:
- Any model: replace pulse rifle with pulse carbine (free)
- Whole squad: add photon grenades (+1 pts per model)
- Whole squad: add emp grenades (+3 pts per model)
- Up to 1 model: becomes Veteran Shas'ui (+10 pts)
- Veteran Shas'ui: may take up to 100 points from the Infantry Wargear list. requires option shasui
- Veteran Shas'ui: add markerlight (+10 pts). requires option shasui

Transport: devilfish (squad of 12 or fewer).

- Same unit size, weapons and options as a Fire Warrior team; each model costs 2 points more and has +1 Ballistic Skill.

### Aun'Va (p. 42)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Aun'Va | 205 | 1 | 3 | 2 | 3(5) | 4 | 1 | 1 | 10 | 4+* |
| Honour Guard | 0 | 4 | 4 | 3(5) | 3(5) | 2 | 3 | 3 | 10 | 4+* |

Squad: Aun'Va and two Honour Guards.

**The Paradox of Duality.** Aun'Va's staff. It raises his Toughness and that of his Honour Guards to 5 and gives them a 4+ cover save that may be re-rolled when failed. It also counts as a close combat weapon.
- Instant Death is worked out against the unmodified Toughness of 3.

**Supremely Inspiring Presence.** Every Tau unit that can draw a line of sight to Aun'Va counts as Stubborn.
- Kroot, Vespid and drones get no benefit.
- Under Night Fighting, roll to see whether the unit can see him.

**Ultimate Price of Failure.** If Aun'Va is removed as a casualty, every Tau unit on the table that is not in close combat or falling back takes a Morale check.
- Kroot, Vespid and drones are not affected.
- Every unit that takes the test gains Preferred Enemy against the enemy army and Furious Charge.

- Tau armies of 1,500 points or more only, as one HQ choice. Nothing may be added from the Armoury.
- Aun'Va always has his two Honour Guards; the three models are one unit, so he is not an independent character.
- Each guard has the Counter-attack universal special rule.
- The guards' Strength 3(5) is the honour blade's +2 already applied; the Toughness 3(5) is the Paradox of Duality.
- The book says Aun'Va may never serve alongside Commander Farsight (p. 44).

### Commander Farsight (p. 44)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Farsight | 170 | 5 | 4 | 5 | 4 | 4 | 5 | 4 | 10 | 3+ |

Equipment: xv8 crisis battlesuit, hard wired target lock, shield generator, bonding knife, plasma rifle, dawn blade.

Options:
- may lead a crisis bodyguard team

**Dawn blade.** Close combat weapon. Hits from it allow no armour save, and against vehicles Farsight rolls 2D6+5 for armour penetration.

**Ork Fighter.** Every Tau model in an army led by Farsight has Preferred Enemy against Orks.

**Breakaway Faction.** Farsight's army may contain no Ethereals, Kroot or Vespid. Crisis battlesuit teams become a 1+ choice like Fire Warriors, and six other unit types become 0-1.
- 0-1 each: Stealth teams, Pathfinder teams, Hammerheads, Broadside teams, Sky Rays and Piranha teams.

**Blood Brothers.** Every model in Farsight's army that has access to the Armoury gets a bonding knife free.

- Tau armies of 1,500 points or more only, as an HQ choice. Nothing may be added from the Armoury.
- He may never be in the same force as Aun'Va or Commander Shadowsun.
- Independent character unless he has a Bodyguard.
- His Bodyguard follows the Commander's Bodyguard entry but is 1-7 Crisis battlesuits.
- His loadout is fixed as listed; the entry names only two hard-point systems (plasma rifle and shield generator).
- The 4+ invulnerable save shown is from his shield generator.

### Commander Shadowsun (p. 46)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shadowsun | 175 | 4 | 5 | 4 | 3 | 3 | 4 | 4 | 10 | 3+ |
| Drone | 0 | 2 | 0 | 3 | 3 | 1 | 2 | 1 | n/a | 3+ |

Squad: Shadowsun, a command-link drone and two Shield Drones.

Equipment: xv22 battlesuit, multi tracker, advanced target lock, drone controller, command link drone, shield drone, fusion blaster, bonding knife.

**XV22 battlesuit.** Gives Shadowsun Acute Senses, a stealth field generator and a built-in shield generator with a 4+ invulnerable save.

**Command-link drone.** Tau units within 18" of Shadowsun may use her Leadership for Morale, Pinning and Target Priority tests.
- Vespid units with a living Strain Leader benefit. Kroot units do not.

- Tau armies of 1,500 points or more only, as an HQ choice. Nothing may be added from the Armoury.
- She counts as the compulsory 1+ Commander.
- If she is taken, no other Tau model may select 'the same equipment from the Special Issue Wargear list'. None of her listed items appears in the Armoury's Special Issue lists by name, so this has no effect on the lists as printed.
- Independent character except when accompanied by her drones.
- Her advanced target lock lets her fire at two enemy units with no Target Priority test; the two fusion blasters are separate weapons, not twin-linked.
- The book says she may never serve alongside Commander Farsight (p. 44).
- The entry prints a single 'Drone' profile for her three drones. It differs from the Armoury Shield Drone (BS 2, I 4): this line has BS 0 and I 2.

## Elites

### XV8 Crisis Battlesuit Team (p. 34)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shas'ui | 25 | 2 | 3 | 5 | 4 | 2 | 2 | 2 | 8 | 3+ |
| Shas'vre | +10 | 3 | 3 | 5 | 4 | 2 | 3 | 2 | 8 | 3+ |

Squad: 1-3 Shas'ui.

Equipment: xv8 crisis battlesuit.

Options:
- Any model: each must fill three hard points with battlesuit weapon systems and/or support systems (twin-linked weapon = 2 hard points); no Special Issue items unless upgraded to Shas'vre
- Up to 1 model: becomes Team Leader (+5 pts)
- Team Leader: may take up to 100 points from the Battlesuit Wargear list. requires option team-leader
- Team Leader: becomes Shas'vre (+5 pts). requires option team-leader; The entry says the upgrade gives 'access to Special Issue wargear'. Reading used: every Special Issue item (weapon systems, support systems and wargear), as for a Bodyguard.

- The +10 on the Shas'vre profile line is the two steps added together: team leader (+5), then Shas'vre (+5).
- A one-model team is a Monat for the ejection system and vectored retro-thrusters.

### Stealth Team (p. 35)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shas'ui | 30 | 2 | 3 | 4 | 3 | 1 | 2 | 2 | 8 | 3+ |
| Shas'vre | +10 | 3 | 3 | 4 | 3 | 1 | 3 | 2 | 8 | 3+ |

Squad: 3-6 Shas'ui.

Equipment: burst cannon, stealth armour, stealth field generator.

Options:
- Whole squad: every member may take one battlesuit support system (all or none; each may pick a different one; no Special Issue items)
- Up to 2 models (1 in 3): replace burst cannon with fusion blaster (+2 pts per model)
- Up to 1 model: becomes Team Leader (+5 pts)
- Team Leader: may take up to 100 points from the Battlesuit Wargear list. requires option team-leader
- Team Leader: becomes Shas'vre (+5 pts). requires option team-leader
- Team Leader: add markerlight (+10 pts). requires option team-leader

- Support systems: either every member takes one or none does; each member may pick a different system.
- Fusion blasters: one model in every three, so 1 in a team of 3-5 and 2 in a team of 6. The team leader or Shas'vre may be one of them.
- The +10 on the Shas'vre profile line is the two steps added together: team leader (+5), then Shas'vre (+5).
- The entry gives the Stealth Shas'vre no Special Issue access.
- Drones attached to the team infiltrate with it. If the mission has no Infiltrate rule the team deploys with the rest of the army.

## Troops

### Fire Warrior Team (1+) (p. 36)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shas'la | 10 | 2 | 3 | 3 | 3 | 1 | 2 | 1 | 7 | 4+ |
| Shas'ui | +10 | 2 | 3 | 3 | 3 | 1 | 2 | 2 | 8 | 4+ |

Squad: 6-12 Fire Warriors.

Equipment: pulse rifle.

Options:
- Any model: replace pulse rifle with pulse carbine (free)
- Whole squad: add photon grenades (+1 pts per model)
- Whole squad: add emp grenades (+3 pts per model)
- Up to 1 model: becomes Shas'ui (+10 pts)
- Shas'ui: may take up to 100 points from the Infantry Wargear list. requires option shasui
- Shas'ui: add markerlight (+10 pts). requires option shasui

Transport: devilfish (squad of 12 or fewer).

### Kroot Carnivore Squad (p. 37)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Kroot | 7 | 4 | 3 | 4 | 3 | 1 | 3 | 1 | 7 | - |
| Shaper | +21 | 4 | 3 | 4 | 3 | 3 | 3 | 3 | 8 | 6+ |
| Kroot Hound | 6 | 4 | 0 | 4 | 3 | 1 | 5 | 2 | 7 | - |
| Krootox Rider | 35 | 4 | 3 | 6 | 3 | 3 | 3 | 3 | 7 | - |

Squad: 10-20 Kroot, 0-12 Kroot Hounds and 0-3 Krootox Riders.

Equipment: kroot rifle.

Options:
- Up to 1 model: becomes Shaper (+21 pts)
- Whole squad: armour (+1 pts per model). requires option shaper; 6+ armour save
- Shaper: one of: pulse rifle +5; pulse carbine +5. requires option shaper

**Fieldcraft.** In woods and jungles Kroot add 1 to their cover save, need no Difficult Terrain test (they always move up to 6"), and can see and shoot through 12" of that terrain, not 6".

- Infiltrate is lost if the squad includes a Krootox Rider.
- The 6+ armour save is bought for the whole squad and only if it has a Shaper. The summary shows it as "-/6" for Kroot, Hounds and Krootox Riders.
- The Shaper's save is printed as "6" in both the entry and the summary; read as 6+.
- The Shaper replaces one of the 10-20 Kroot.

## Fast Attack

### Gun Drone Squadron (p. 38)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Gun Drone | 12 | 2 | 2 | 3 | 3 | 1 | 4 | 1 | 7 | 4+ |

Squad: 4-8 Gun Drones.

Equipment: twin linked pulse carbine.

**Deep Strike.** The squadron may arrive by Deep Strike in missions that use that rule.

### Pathfinder Team (p. 38)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shas'la | 12 | 2 | 3 | 3 | 3 | 1 | 2 | 1 | 7 | 4+ |
| Shas'ui | +10 | 2 | 3 | 3 | 3 | 1 | 2 | 2 | 8 | 4+ |

Squad: 4-8 Pathfinders and a Devilfish.

Equipment: pulse carbine, markerlight.

Options:
- Whole squad: add photon grenades (+1 pts per model)
- Whole squad: add emp grenades (+3 pts per model)
- Up to 3 models: replace pulse carbine, markerlight with rail rifle, target lock (+10 pts per model)
- Up to 1 model: becomes Shas'ui (+10 pts)
- Shas'ui: may take up to 100 points from the Infantry Wargear list. requires option shasui

Transport: devilfish.

**Marker Beacon.** Tau units that Deep Strike onto a point the Pathfinders' Devilfish can see may re-roll the Scatter dice.
- The Devilfish must already be on the table at the start of that turn.

- The team must buy a Devilfish for 80 points; it is not optional.
- Rail rifles may not go to the team leader.
- The Pathfinder Shas'ui has no markerlight purchase option in the entry; every Pathfinder already carries one.

### Piranha Light Skimmer Team (p. 39)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 60 | 11 | 10 | 10 | 3 | skimmer, fast, open-topped |

Crew: Tau Fire caste.

Squad: 1-5 Piranhas.

Equipment: burst cannon, vehicle gun drones.

Options:
- Any model: replace burst cannon with fusion blaster (+5 pts)
- Any model: vehicle upgrades: sensor spines, vehicle targeting array, vehicle blacksun filter, flechette discharger, decoy launchers, disruption pod, vehicle target lock, seeker missile

- The multi-tracker is the one vehicle upgrade a Piranha may not take.
- All the Gun Drones of a Piranha team detach at the same time and form a single unit.
- The entry does not mention landing gear for the Piranha.

### Vespid Stingwings (p. 39)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Stingwing | 16 | 3 | 3 | 3 | 4 | 1 | 5 | 1 | 6 | 5+ |
| Strain Leader | 22 | 3 | 3 | 3 | 4 | 1 | 5 | 1 | 9 | 5+ |

Squad: Strain Leader and 3-10 Stingwings.

Equipment: neutron blaster.

**Skilled Flyers.** Vespid may re-roll failed Dangerous Terrain tests.

- The entry's Fleet of Wing rule is the Fleet universal special rule.
- Ordinary jump infantry, not jet packs.
- While the Strain Leader is alive the unit may spend markerlight counters and may use Commander Shadowsun's Leadership through her command-link drone.

## Heavy Support

### XV88 Broadside Battlesuit Team (p. 40)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shas'ui | 70 | 2 | 3 | 5 | 4 | 2 | 2 | 2 | 8 | 2+ |
| Shas'vre | +10 | 3 | 3 | 5 | 4 | 2 | 3 | 2 | 8 | 2+ |

Squad: 1-3 Broadside Shas'ui.

Equipment: xv88 broadside battlesuit, twin linked railgun, smart missile system.

Options:
- Any model: each must take one battlesuit support system (no Special Issue items)
- Any model: replace smart missile system with twin linked plasma rifle (+10 pts)
- Up to 1 model: becomes Team Leader (+5 pts)
- Team Leader: may take up to 100 points from the Battlesuit Wargear list. requires option team-leader
- Team Leader: becomes Shas'vre (+5 pts). requires option team-leader

- Every team member must take exactly one support system.
- The +10 on the Shas'vre profile line is the two steps added together: team leader (+5), then Shas'vre (+5).
- The entry gives the Broadside Shas'vre no Special Issue access.
- The plasma rifle swap is read as a per-model choice; the entry does not say whether the whole team must match.
- An advanced stabilisation system must be taken by every member or by none.

### Sniper Drone Teams (0-1) (p. 40)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Spotter | 80 | 2 | 4 | 3 | 3 | 1 | 2 | 1 | 8 | 4+ |
| Sniper Drone | 0 | 2 | 3 | 3 | 3 | 1 | 4 | 1 | 7 | 4+ |

Squad: One Spotter and three Sniper Drones per team.

Equipment: stealth field generator, targeting array.

**Sniper Drone teams.** One Heavy Support choice buys one, two or three teams at 80 points each, and an army may make that choice only once. A team is never a scoring unit.

- The targeting array bonus is already included in the Ballistic Skills shown.
- The team has no options.

### Hammerhead Gunship (p. 41)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 90 | 13 | 12 | 10 | 4 | tank, skimmer |

Crew: Tau Fire caste.

Equipment: landing gear, vehicle targeting array.

Options:
- Primary weapon system (must take one): ion cannon +15 or railgun +50
- Secondary weapon system (must take one): two burst cannons +10 (not twin-linked), a pair of Gun Drones +20, or a smart missile system +20
- vehicle upgrades: sensor spines, vehicle multi tracker, vehicle blacksun filter, vehicle target lock, flechette discharger, disruption pod, decoy launchers, seeker missile

- The base cost of 90 points buys the hull only. A primary and a secondary weapon system must both be added, so the cheapest Hammerhead is 115 points.
- The targeting array is built in at no cost and its +1 is already in the Ballistic Skill of 4, so it is left out of the upgrade list here.
- The entry allows 'any of the vehicle upgrades permitted by the Tau Armoury'.

### Sky Ray Missile Defence Gunship (p. 41)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 125 | 13 | 12 | 10 | 3 | tank, skimmer |

Crew: Tau Fire caste.

Equipment: landing gear, seeker missile, networked markerlight, vehicle target lock.

Options:
- Secondary weapon system (must take one): two burst cannons +10 (not twin-linked), a pair of Gun Drones +20, or a smart missile system +20
- vehicle upgrades: sensor spines, vehicle targeting array, vehicle blacksun filter, vehicle multi tracker, flechette discharger, disruption pod, decoy launchers

**Sky Ray seeker missiles.** The Sky Ray carries six turret-mounted seeker missiles and can launch them itself, using its two networked markerlights and its target lock to engage up to two different targets in a Shooting phase.
- The two networked markerlights count as defensive weapons.

- A secondary weapon system must be added, so the cheapest Sky Ray is 135 points.
- The Sky Ray's upgrade list leaves out the target lock (already fitted) and extra seeker missiles.

## Transport

### Devilfish Troop Carrier (p. 36)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 80 | 12 | 11 | 10 | 3 | tank, skimmer |

Crew: Tau Fire caste; Transport: 12; Fire points: 0; Access points: Hatches at the rear and on each side of the hull.

Equipment: burst cannon, vehicle gun drones, landing gear.

Options:
- replace vehicle gun drones with smart missile system (+20 pts)
- vehicle upgrades: sensor spines, vehicle targeting array, vehicle multi tracker, vehicle blacksun filter, vehicle target lock, flechette discharger, disruption pod, decoy launchers, seeker missile

- Carries up to twelve models. It may not carry models in XV battlesuits.
- No fire points; passengers cannot shoot from inside.
- Models getting in or out must be within 2" of an access hatch.
- The pair of Gun Drones follows the vehicle Gun Drone rules in wargear.yaml.
- A Pathfinder team's Devilfish is compulsory and carries a marker beacon (units-fast-attack.yaml).

## Armoury

**Battlesuit weapon systems:** Airbursting fragmentation projector 20; Burst cannon 8; Cyclic ion blaster 15; Flamer 4; Fusion blaster 12; Missile pod 12; Plasma rifle 20.

**Battlesuit support systems:** Advanced stabilisation system 10; Blacksun filter 3; Command & control node 10; Drone controller 0; Multi-tracker 5; Positional relay 15; Shield generator 20; Target lock 5; Targeting array 10; Vectored retro-thrusters 10.

**Battlesuit wargear:** Bonding knife 5; Ejection system 15; Failsafe detonator 15; Gun Drone 10; Iridium armour 20; Hard-wired blacksun filter 3; Hard-wired drone controller 0; Hard-wired multi-tracker 5; Hard-wired target lock 5; Marker Drone 30; Shield Drone 15; Stimulant injector 10.

**Infantry wargear:** Bonding knife 5; EMP grenades 3; Honour blade 10; Hard-wired blacksun filter 3; Hard-wired drone controller 0; Hard-wired multi-tracker 5; Hard-wired target lock 5; Gun Drone 10; Marker Drone 30; Shield Drone 15.

**Vehicle upgrades:** Sensor spines 10; Targeting array 5; Multi-tracker 10; Blacksun filter 5; Target lock 5; Flechette discharger 10; Disruption pod 5; Decoy launchers 5; Seeker missile 10.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Burst cannon | 18" | 5 | 5 | Assault 3 |
| Flamer | Template | 4 | 5 | Assault 1, Template |
| Ion cannon | 60" | 7 | 3 | Heavy 3 |
| Kroot rifle | 24" | 4 | 6 | Rapid Fire |
| Kroot gun | 48" | 7 | 4 | Rapid Fire |
| Markerlight | 36" | n/a | n/a | Heavy 1 |
| Networked markerlight | 36" | n/a | n/a | Heavy 1 |
| Missile pod | 36" | 7 | 4 | Assault 2 |
| Plasma rifle | 24" | 6 | 2 | Rapid Fire |
| Pulse rifle | 30" | 5 | 5 | Rapid Fire |
| Pulse carbine | 18" | 5 | 5 | Assault 1, Pinning |
| Pulse pistol | 12" | 5 | 5 | Pistol |
| Fusion blaster | 12" | 8 | 1 | Assault 1, Melta |
| Railgun (battlesuit) | 72" | 10 | 1 | Heavy 1 |
| Railgun (Hammerhead) (Solid shot) | 72" | 10 | 1 | Heavy 1 |
| Railgun (Hammerhead) (Submunition) | 72" | 6 | 4 | Heavy 1, Large blast |
| Rail rifle | 36" | 6 | 3 | Heavy 1, Pinning |
| Seeker missile | Unlimited | 8 | 3 | Heavy 1 |
| Smart missile system | 24" | 5 | 5 | Heavy 4 |
| Vespid neutron blaster | 12" | 5 | 3 | Assault 1 |
| Airbursting fragmentation projector | G18 | 4 | 5 | Assault 1, Large blast, Barrage |
| Cyclic ion blaster | 18" | 3 | 4 | Assault 5 |

## Wargear

- **XV8 Crisis battlesuit** (p. 27): 3+ save suit with a jet pack. Gives Acute Senses and Deep Strike, and lets the wearer fire Rapid Fire weapons as if stationary.
- **Stealth armour** (p. 27): Smaller jet pack suit with a built-in stealth field generator. Gives Acute Senses and Deep Strike.
- **XV88 Broadside battlesuit** (p. 27): 2+ save suit without a jet pack. Gives Acute Senses and lets the wearer fire Rapid Fire weapons as if stationary.
- **XV22 battlesuit** (p. 47): Commander Shadowsun's experimental suit: Acute Senses, a stealth field generator and a built-in shield generator (4+ invulnerable save).
- **Airbursting fragmentation projector** (p. 25): Guess-range large blast weapon that allows no cover saves. It may be fired on the move without penalty and never benefits from markerlight counters.
- **Cyclic ion blaster** (p. 26): Five-shot assault weapon. A to-wound roll of 6 counts as AP 1, whatever the target's Toughness.
- **Advanced stabilisation system** (p. 25): In its Movement phase the suit may choose to be Slow and Purposeful for the rest of the turn; if it does, it gives up its Assault phase jet pack move.
- **Blacksun filter** (p. 26): Doubles the distance rolled for how far the model can see under Night Fighting. Only models that have the filter get the benefit, so a lone equipped model may be the only one in its team able to fire.
- **Command and control node** (p. 26): Friendly units with a model within 12" of the bearer may use the bearer's Leadership for Target Priority tests.
- **Drone controller** (p. 26): The model must take one or two drones (Gun, Marker or Shield, in any mix) from the Wargear list.
- **Multi-tracker** (p. 26): The model may fire two battlesuit weapon systems in the same turn.
- **Positional relay** (p. 27): From the second turn on, if the bearer is on the table at the start of the turn, the Tau player may bring on a single unit from Reserve on a D6 roll of 2+. If the relay is used, no other Reserve units arrive that turn.
- **Shield generator** (p. 27): 4+ invulnerable save.
- **Target lock** (p. 28): The model may shoot at a different enemy unit from the rest of its unit.
- **Targeting array** (p. 28): +1 Ballistic Skill, to a maximum of BS 5.
- **Vectored retro-thrusters** (p. 28): The model has Hit & Run. Only for independent characters and one-model teams (Monats), and only if they have no drones.
- **Bonding knife** (p. 26): While the bearer is alive, his team may regroup even when it is below half strength.
- **Ejection system** (p. 26): If the wearer loses his last Wound to shooting that does not cause Instant Death, replace the suit with a pilot model on foot.
- **Failsafe detonator** (p. 26): When the bearer's team loses an assault and has to fall back, he may stay behind and blow up his suit.
- **Iridium armour plates** (p. 26): Armour save becomes 2+, but the suit's extra Assault phase move is D6" instead of 6".
- **Stimulant injector** (p. 27): The model has Feel No Pain.
- **Hard-wired blacksun filter** (p. 25): A blacksun filter worn by the model; uses no hard point.
- **Hard-wired drone controller** (p. 25): A drone controller worn by the model; uses no hard point.
- **Hard-wired multi-tracker** (p. 25): A multi-tracker worn by the model; uses no hard point.
- **Hard-wired target lock** (p. 25): A target lock worn by the model; uses no hard point.
- **Stealth field generator** (p. 27): An enemy that wants to shoot at a unit made up entirely of stealth-field models must first roll 2D6x3 for how far it can see, as if it were night.
- **Smart missile system** (p. 27): Needs no line of sight and no Target Priority test, and ignores Night Fighting. The target may claim cover it is standing in, or cover it is touching that lies between it and the firer.
- **EMP grenades** (p. 28): Used against vehicles in an assault, hitting in the same way as other grenades. For each hit roll a D6: 4-5 is a glancing hit, 6 is a penetrating hit.
- **Honour blade** (p. 28): Two-handed close combat weapon giving +2 Strength. The bearer cannot claim the bonus for an additional weapon.
- **Symbols of office** (p. 33): The Ethereal's standard equipment; counts as a pair of close combat weapons (+1 Attack).
- **Photon grenades** (p. 29): Models charging a unit that carries photon grenades get no bonus Attack for charging. Other special attacks they gain from charging still apply.
- **Networked markerlight** (p. 29): A markerlight that is fired before the rest of its own unit, so that unit may spend the counters it scores. Otherwise follows the markerlight rules.
- **Markerlight** (p. 29): Fired as a Heavy 1 weapon; each hit places a counter that other Tau units spend for bonuses when shooting at the target.
- **Kroot rifle** (p. 29): Rapid Fire rifle with fighting blades: a model armed with one counts as having an additional close combat weapon.
- **Pulse carbine** (p. 29): Shorter-ranged pulse weapon. A unit that suffers at least one wound from pulse carbine fire takes a Pinning test.
- **Ferocious fangs** (p. 37): A Kroot Hound's only weapon; the book gives it no special rule.
- **Command-link drone** (p. 47): Commander Shadowsun's drone. Tau units within 18" of her may use her Leadership for Morale, Pinning and Target Priority tests.
- **Advanced target lock** (p. 46): Commander Shadowsun's target lock: she may fire at two enemy units with no Target Priority test.
- **Blacksun filter (vehicle)** (p. 30): The vehicle doubles the distance rolled for how far it can see under Night Fighting.
- **Decoy launchers** (p. 30): When an Immobilised result is rolled on the Glancing Hit table, the Tau player may make the opponent re-roll it. The second result stands even if it is worse.
- **Disruption pod** (p. 30): Weapons fired at the vehicle from more than 12" away treat it as an obscured target.
- **Flechette discharger** (p. 30): Each model attacking the vehicle in close combat is wounded on a D6 roll of 4+ before it makes its attacks. Saves are allowed.
- **Gun Drones (vehicle)** (p. 30): A pair of Gun Drones carried in recesses on the hull. While attached they fire as part of the vehicle with their own Ballistic Skill, on top of the weapons the vehicle could normally fire.
- **Landing gear** (p. 30): In a turn in which the vehicle does not move it may choose to stop counting as a skimmer until it next moves. Not available on the first turn of the game.
- **Multi-tracker (vehicle)** (p. 30): The vehicle fires its weapons as if it were a fast vehicle.
- **Seeker missile** (p. 30-31): A one-shot missile that the carrying vehicle cannot fire itself. It is launched when a markerlight counter is spent on it and is resolved at Ballistic Skill 5.
- **Sensor spines** (p. 31): Instead of moving normally the vehicle may fly nap-of-the-earth: it counts as moving through terrain, not over it, so it can claim to be obscured like a ground vehicle in the same spot, and it ignores the effects of dangerous terrain.
- **Targeting array (vehicle)** (p. 31): +1 to the vehicle's Ballistic Skill.
- **Target lock (vehicle)** (p. 31): Each of the vehicle's weapons may fire at a different enemy unit, subject to line of sight.
- **Marker beacon** (p. 38): Fitted to a Pathfinder team's Devilfish. Tau units arriving by Deep Strike at a point the Devilfish can see may re-roll the Scatter dice.
- **Gun Drone** (p. 31): Drone armed with a twin-linked pulse carbine.
- **Shield Drone** (p. 31): Unarmed drone with a 4+ invulnerable save. Its Toughness and armour save always equal those of the model it accompanies.
- **Marker Drone** (p. 31): Drone carrying a networked markerlight. Its targeting array is already included in the BS of 3.
- **Sniper Drone** (p. 31): Drone armed with a rail rifle, fielded only in Sniper Drone teams. Its targeting array is already included in the BS of 3.

