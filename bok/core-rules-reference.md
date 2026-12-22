# Warhammer 40,000 4th edition: core rules reference

A streamlined digest of the 2004 rulebook, written for the 4th edition conversion project. Each entry is a summary in plain words; the page number points to the full rule in the printed book. Generated from the YAML files in `bok/rules/`.

## Contents

- [Basics](#basics) (pp. 4-14)
- [Movement Phase](#movement-phase) (pp. 15-17)
- [Shooting Phase](#shooting-phase) (pp. 18-27)
- [Weapons](#weapons) (pp. 28-32)
- [Assault Phase](#assault-phase) (pp. 36-46)
- [Morale](#morale) (pp. 47-49)
- [Characters](#characters) (pp. 50-52)
- [Unit Type Rules](#unit-type-rules) (pp. 53-57)
- [Vehicles](#vehicles) (pp. 58-73)
- [Universal Special Rules](#universal-special-rules) (pp. 74-76)
- [Organising a Battle](#organising-a-battle) (pp. 77-86)

## Basics

*Rulebook pp. 4-14*

### Dice

All rolls use six-sided dice (D6), sometimes modified, added together or multiplied. *(p. 5)*

- D6+2 means roll and add 2. 2D6 means roll two dice and add them. D6x5 means roll and multiply by 5.
- D3: roll a D6 and halve it, rounding up (1-2 = 1, 3-4 = 2, 5-6 = 3).

### Scatter dice

Roll the Scatter dice near the target point; an arrow shows the direction the shot deviates, a HIT means it lands on target. *(p. 5)*

- For weapons that always scatter, use the small arrow on the HIT face for direction.
- Without a Scatter dice, roll a D6 against the book's diagram. 5 or 6 is on target; 1-4 give a direction.

See also: Blast weapons, Barrage weapons, Ordnance weapons.

### Re-rolls

A re-rolled dice must keep its second result, and no dice can ever be re-rolled more than once. *(p. 5)*

### Models

Every miniature is either a non-vehicle model, with a characteristics profile, or a vehicle model, with a vehicle profile. *(p. 6)*

- Vehicles are machines that enclose their crew. Bikes are not vehicles; they are treated as part of their rider.
- 'Model' on its own covers both kinds.

See also: Characteristics, Vehicle profile.

### Bases and measuring

A model occupies the area of its base; measure to and from the closest edge of the base. *(p. 6)*

- For models without a base (usually vehicles), measure to the hull or main body.
- The base supplied with a model is the minimum size. A larger base is allowed, a smaller one is not.

### Model height (Size)

Every model and Area Terrain feature belongs to one of three height bands, used for line of sight and target priority. *(p. 7)*

- If either the observer or the observed is in a higher band than whatever is in the way, line of sight is clear.

| Size | Covers |
|---|---|
| 1 | Small Targets |
| 2 | Standard Targets: every model not in the other two bands |
| 3 | Large Targets: monstrous creatures and vehicles |

See also: Line of sight, Line of sight and Area Terrain, Small Targets.

### Units

Models fight in units. A unit is several models acting together, or a single large or powerful model. *(p. 8-10)*

- The Movement, Shooting, Assault and Morale rules are written for infantry; other unit types modify them.

| Unit type | What it is | Rules |
|---|---|---|
| Infantry | Foot troops; the default unit type | core rules |
| Jump infantry | Jump packs, jet packs, wings, teleport devices | unit-types.jump-infantry |
| Bikes and jetbikes | Riders on bikes or jetbikes | unit-types.bikes, unit-types.jetbikes |
| Beasts and cavalry | Hunting animals, or riders on living mounts; one combined profile, riders never dismount | unit-types.beasts-cavalry |
| Monstrous creatures | Huge creatures, usually single models | unit-types.monstrous-creatures |
| Artillery | Gun models plus crew; hits can land on either | unit-types.artillery |
| Vehicles | War machines; single models or squadrons of one to three | vehicles.* |

### Characteristics

Non-vehicle models have nine characteristics, each rated 0 to 10. Higher is better for all except Save. *(p. 12)*

- A characteristic of 0 means no ability at all in that area (BS 0 cannot shoot, A 0 cannot attack).
- Reference points given by the rulebook: a human is WS 3, S 3, T 3; a Space Marine is WS 4, BS 4, S 4, T 4, I 4, Ld 8, Sv 3+.

| Abbr | Name | Used for |
|---|---|---|
| WS | Weapon Skill | Hitting in close combat |
| BS | Ballistic Skill | Hitting with ranged attacks |
| S | Strength | Wounding in close combat |
| T | Toughness | Resisting wounds |
| W | Wounds | Damage the model can take before removal |
| I | Initiative | Order of striking in close combat |
| A | Attacks | Number of close combat attacks |
| Ld | Leadership | Leadership tests and Morale checks |
| Sv | Save | Armour saving throw, written as 3+, 4+ and so on |

### Leadership tests

Roll 2D6; the test is passed if the total is equal to or under the unit's Leadership. *(p. 13)*

- Modifiers apply to the Leadership value, for example -1 when the unit is below half its starting strength.

See also: Morale checks, Target priority.

### Points values

Each profile carries a points cost per model that expresses its battlefield value. *(p. 13)*

- The rulebook's own benchmark: a Space Marine costs 15 points and a Termagant 7.

Note: This benchmark is one of the anchors for converting modern points costs.

### The turn

Players alternate player turns. Each player turn has three phases, in order - Movement, Shooting, Assault. *(p. 14)*

- A game turn is one player turn for each player.
- Both sides fight in every Assault phase, but only the player whose turn it is may launch assaults.
- Events that interrupt a turn are resolved, then the turn sequence carries on as normal.

See also: Moving units, Who can shoot, Assault phase order.

### First turn and game length

Normally both players roll a D6 and the higher roller chooses to go first or second; most games last six game turns. *(p. 14)*

- Missions can fix who goes first, set a random length, or end the game at once when an objective is met.

See also: Standard missions.

## Movement Phase

*Rulebook pp. 15-17*

### Moving units

In your Movement phase you may move any, all or none of your units, one unit at a time. *(p. 15)*

- Finish one unit's move before starting the next. Once you start another unit, earlier moves cannot be changed.
- A unit that stays still usually shoots better.

See also: Moving and shooting.

### Movement distance

Infantry move up to 6". *(p. 15)*

- A model may not move through a friendly model, or through a gap between friendly models narrower than its own base.
- In the Movement phase a model may not move within 1" of an enemy model (wrecked vehicles are ignored). Contact with the enemy is only made in the Assault phase.
- A unit moves at the speed of its slowest model.
- Models may turn freely while moving; infantry facing does not matter.

### Unit coherency

After moving, a unit's models must form a chain with no more than 2" between one model and the next. *(p. 15-16)*

- A unit that has lost coherency (usually through casualties) must move to restore it in its next Movement phase.
- If it cannot restore coherency, it may not shoot or launch an assault until it has.
- A unit that cannot move in its next turn restores coherency at the first opportunity.

### Random and compulsory movement

Units forced to move, or given extra random movement (usually D6" or 2D6"), still obey terrain rules unless their own rules say otherwise. *(p. 16)*

- A random move slowed by difficult terrain is halved, rounding up, unless specified otherwise.

### Terrain types

All terrain is clear, difficult or impassable; agree the class of every feature with your opponent before the game. *(p. 16-17)*

- One feature can be classed differently in different parts (a ruin that is difficult, with an intact tower that is impassable).
- Models may only be placed in impassable terrain if a special rule allows it, they can fly over it like a skimmer, or both players agree.

| Class | Effect | Examples |
|---|---|---|
| Clear | No penalty | Fields, grass, desert, ash wastes, gentle hills |
| Difficult | Slows movement; may also be dangerous | Jungle, woods, ruins, scrub, rocky outcrops, marsh, low walls, hedges, steep hills, shallow water |
| Impassable | No movement through it | Deep water, lava, fully enclosed buildings, towering cliffs |

### Area Terrain

Area Terrain is defined by its boundary and a height class (Size 1 to 3), not by the exact scenery pieces placed inside it. *(p. 17)*

- Scenery inside the boundary can be moved aside to place models.
- The feature's Size decides who can see over it.

See also: Line of sight and Area Terrain, Model height (Size), Cover saves.

### Difficult Terrain test

An infantry unit moving into, through or out of difficult terrain rolls two D6 and may move up to the higher result in inches. *(p. 17)*

- A unit starting outside the terrain that rolls too low to reach it still only moves the distance rolled.
- After rolling you need not move at all, but the unit counts as having moved for shooting once the dice are rolled.
- Some units roll extra dice or re-roll; their own rules say so.

See also: Move Through Cover.

### Moving up and down

A unit may travel up or down the same distance it moves along (move 6" into a building and it may also be placed 6" up). *(p. 17)*

### Dangerous Terrain test

Roll a D6 for every model moving through dangerous terrain; each roll of 1 inflicts a wound with no save of any kind. *(p. 17)*

See also: Bikes, Jump infantry, Vehicles and terrain.

## Shooting Phase

*Rulebook pp. 18-27*

**Sequence**

1. Target priority
2. Line of sight (Check range)
3. Roll to hit
4. Roll to wound
5. Armour saves and Armour Piercing
6. Remove casualties

### Who can shoot

Each unit fires once per Shooting phase, as a whole, at one enemy unit. *(p. 18)*

- Pick your units in any order, but finish one unit's shooting before starting the next.
- Every model in the unit may fire. Infantry fire one weapon each; some units (such as vehicles) may fire more.
- The whole unit fires at a single enemy unit. No splitting fire.
- Individual models may choose not to shoot.

### Target priority

Shooting at anything other than the closest enemy unit needs a Leadership test. *(p. 19)*

- Pass a Leadership test (2D6) to target any enemy unit other than the closest. Fail, and the unit fires at the closest enemy instead.
- Ignore enemy units that cannot be shot at (for example, all models engaged in close combat) and units that are falling back.
- The test is taken even by units that normally never take, or automatically pass, Leadership tests.
- You may not measure range before choosing a target. If it is unclear which enemy is closest, take the test first, then measure.

See also: Leadership tests, Fall back.

### Firing at Large Targets

A unit may declare it is hunting Large Targets and ignore everything else when working out the closest target. *(p. 19)*

- Large Targets are vehicles, artillery and monstrous creatures.
- Having declared, the closest Large Target can be shot without a test.
- A Leadership test is still needed to shoot a Large Target other than the closest one.

See also: Target priority.

### Line of sight

A unit can only target what it can see, judged from the model's eye view. *(p. 20-21)*

- Friendly models do not normally block line of sight, and enemy models are ignored for line of sight.
- Vehicles, wrecks, monstrous creatures and artillery (friend or foe) do block it. You can see over or past them, not through them.
- Skimmers only block line of sight when immobilised or wrecked.
- Models in a close combat block line of sight up to the height of the tallest model fighting. A taller spotter or a taller target is not blocked.
- A model with no line of sight to the target unit cannot fire.
- Target models that no attacker can see cannot be hit or removed as casualties (barrage weapons excepted).
- Line of sight is drawn to the body of the model. A toe, antenna, banner, blade or gun barrel alone does not count.
- A gun model with separate crew needs line of sight from the gun and from at least one crew model.

See also: Line of sight and Area Terrain, Barrage weapons, Model height (Size).

### Line of sight and Area Terrain

Area Terrain uses fixed distances and size comparison instead of the model's eye view. *(p. 21)*

- You can see up to 6" into Area Terrain. Models more than 6" in cannot be seen and cannot see out, unless they are taller than the terrain.
- Firer and target inside the same Area Terrain see each other only within 6", unless one or both are taller than the terrain.
- You cannot see through Area Terrain, even if it is less than 6" deep, to a unit behind it when the terrain is at least as tall as both target and spotter.
- Models taller than the Area Terrain see, and are seen, over it.
- A model on an elevated position adds the height of the terrain piece it stands on.

See also: Terrain types, Model height (Size).

### Check range

Measure only after the target is chosen; shots at targets beyond maximum range miss automatically. *(p. 22)*

- Measure from each firer to the nearest model in the target unit.
- Firing models that are out of range do not shoot.
- Target models that are out of range of the shooting cannot be hit.

See also: Weapon profile.

### Moving and shooting

If any model in a unit moved in the Movement phase, the whole unit counts as having moved. *(p. 22)*

- What a moving unit can fire depends on weapon type.

See also: Weapon types at a glance.

### Roll to hit

Roll a D6 per shot; the score needed is 7 minus the firer's Ballistic Skill. *(p. 22)*

- A roll of 1 always misses. There are normally no automatic hits.
- Roll a unit's dice together; use different colours for different weapons or Ballistic Skills.

| Bs | To hit |
|---|---|
| 1 | 6+ |
| 2 | 5+ |
| 3 | 4+ |
| 4 | 3+ |
| 5+ | 2+ |

### Roll to wound

For each hit, compare the weapon's Strength with the target's Toughness on the Damage Chart. *(p. 23)*

- In a unit with mixed Toughness, use the value the majority of models have. With no majority, use the lowest.

| When | Roll needed |
|---|---|
| S >= T + 2 | 2+ |
| S == T + 1 | 3+ |
| S == T | 4+ |
| S == T - 1 | 5+ |
| S == T - 2 or S == T - 3 | 6+ |
| S <= T - 4 | no effect |

See also: Instant Death.

### Armour saves and Armour Piercing

A wounded model rolls a D6 and is saved on its Save value or better, unless the weapon's AP beats its armour. *(p. 24)*

- If the weapon's AP is equal to or lower than the model's armour save, no armour save is allowed.
- If the AP is higher than the armour save, the save is taken as normal.
- A weapon with "AP -" never removes an armour save.
- {'Order of resolution': 'first remove a model for each wound that allows no save, then roll all remaining saves together and remove one model per failed save.'}

See also: Mixed armour, Cover saves, Invulnerable saves.

### Cover saves

Models in or behind cover get a cover save that Armour Piercing does not affect. *(p. 25)*

- A model has cover when it is within Area Terrain, or when the firer's line of sight crosses cover that partially obscures it.
- Area Terrain gives cover to models up to one size larger than itself (Size 2 terrain covers a Size 3 monstrous creature; Size 1 terrain does not).
- Ignore cover that the firers occupy or touch, unless the target unit occupies the same cover.
- A unit partly in cover gets cover saves for every model if more of the models that can be hit are in cover than outside it; otherwise no model gets one.
- Cover saves can never be better than 2+. A roll of 1 always fails.

| Save | Cover | Area terrain sizes |
|---|---|---|
| 6+ | Bushes, high grass, crops, fences, railings | 1-2 |
| 5+ | Crates, barrels, pipes, logs, partially behind hill crests, woods, jungles | 1-3 |
| 4+ | Wrecks, vehicles, wreckage, craters, rubble, rocks, ruins, walls, buildings, trenches, gun pits, emplacements | 2-3 |
| 3+ | Bunkers, fortified buildings | 2-3 |

See also: More than one save.

### Invulnerable saves

An invulnerable save may always be taken, whatever the weapon's AP and even against hits that ignore armour saves. *(p. 25)*

See also: More than one save.

### More than one save

A model only ever makes one saving throw per wound. *(p. 25)*

- With several saves available (armour, invulnerable, cover), the owning player chooses which to use before rolling.

See also: Mixed armour.

### Remove casualties

The owner of the target unit chooses which models are removed, from those within the attackers' range and line of sight. *(p. 26-27)*

- Each wound must go on a different model; hits cannot be stacked on one model.
- Any model in range and line of sight may be chosen, including models at the back of the unit.
- Special weapons and squad leaders may be kept alive as long as other eligible models remain.

See also: Torrent of fire, Models with more than one Wound.

### Torrent of fire

When one enemy unit's shooting causes at least as many wounding hits as the target has models, the shooter nominates one model that must take a save. *(p. 26-27)*

- The nominated model must be one that could be a casualty.
- The owning player chooses which wounding hit that model saves against, and which of its saves to use.
- All other saves are then taken as normal.

Note: The rulebook describes this without naming it; the name is the BOK's.

### Morale check for shooting casualties

A unit that loses 25% or more of its models to shooting in a single Shooting phase takes a Morale check. *(p. 27)*

See also: Morale checks.

### Models with more than one Wound

Each unsaved wound removes one Wound; the model is removed when it has none left. *(p. 27)*

- In a unit of multi-Wound models, remove whole models wherever possible. Wounds cannot be spread around to keep models alive.
- Saves are taken exactly as for single-Wound models.

### Instant Death

A model that fails its save against a hit with Strength at least double its Toughness is removed, however many Wounds it has. *(p. 27)*

- Toughness bonuses from wargear, bikes, Chaos Marks and similar do not count. Where a profile shows two Toughness values, use the lower one.
- A save may still be attempted if the weapon's AP allows it.

See also: Roll to wound.

## Weapons

*Rulebook pp. 28-32*

### Weapon profile

Every ranged weapon has a name, maximum range, Strength, Armour Piercing value (AP) and type. *(p. 28)*

- Range is in inches. "Template" means the weapon uses the flamer template instead of a range.
- A 'G' before the range marks a barrage weapon. Two figures (G12"-48") are its minimum and maximum range.
- To wound, use the weapon's Strength, not the firer's.
- The lower the AP, the better the armour it ignores.
- A number after the type is the number of shots per Shooting phase (Heavy 3 fires three shots).
- A weapon with several firing modes or ammunition types has one profile line for each.

See also: Armour saves and Armour Piercing, Weapon types at a glance.

### Weapon types at a glance

Every weapon is Rapid Fire, Pistol, Assault, Heavy or Ordnance; the type decides how movement affects shooting and whether the unit can still assault. *(p. 28-29)*

| Type | If stationary | If moved | May assault after firing |
|---|---|---|---|
| Rapid Fire | 2 shots up to 12", or 1 shot beyond 12" up to maximum range | 2 shots up to 12" | No |
| Pistol | 2 shots up to 12" | 1 shot up to 12" | Yes if it fired once; no if it stayed still to fire twice |
| Assault | Listed shots, full range | Listed shots, full range | Yes |
| Heavy | Listed shots, full range | Infantry cannot fire | No |
| Ordnance | See weapons.ordnance | See weapons.ordnance | No |

See also: Moving and shooting, Vehicles shooting.

### Rapid Fire weapons

An infantry model fires twice at targets up to 12" away; if it did not move it may instead fire once at a target beyond 12", up to maximum range. *(p. 29)*

- A model that wants to charge in the Assault phase may not fire a rapid fire weapon in the Shooting phase.

Example profile: name Boltgun, range 24, S 4, AP 5, type Rapid Fire

### Pistol weapons

A model that moved fires once up to 12"; a model that stayed stationary fires twice up to 12". *(p. 29)*

- A model may fire a pistol once and still charge, but not if it stayed stationary to fire twice.
- Pistols also count as a weapon for fighting with two weapons in close combat.

Example profile: name Bolt pistol, range 12, S 4, AP 5, type Pistol

See also: Two weapons.

### Assault weapons

Fire the listed number of shots at any range, moving or not, and the model may still charge in the Assault phase. *(p. 29)*

Example profile: name Big shoota, range 36, S 5, AP 5, type Assault 3

### Heavy weapons

Fire the listed number of shots at any range, but an infantry unit that moved cannot fire them at all. *(p. 29)*

- The whole unit counts as moving if any of its models moved, so one moving model stops the unit's heavy weapons firing.
- Infantry units that fire heavy weapons may not charge in the Assault phase (rare units are exceptions).
- Vehicles, monstrous creatures, bikes, jetbikes and certain other models move and fire heavy weapons freely.

Example profile: name Ion cannon, range 60, S 7, AP 3, type Heavy 3

See also: Monstrous creatures, Bikes, Vehicles shooting.

### Ordnance weapons

Vehicle or emplacement weapons that place the large Blast marker and scatter instead of rolling to hit. *(p. 29)*

- Place the large Blast marker with one enemy model under the central hole. It may not cover any of your own models or vehicles (wrecks excepted).
- If the hole is beyond maximum range, or there is no line of sight to the target, the shot misses automatically.
- Otherwise roll the Scatter dice and a D6. A HIT lands on target; an arrow moves the marker that many inches in that direction.
- A moving vehicle rolls two D6 for the scatter distance and uses the higher.
- Scatter may carry the marker out of range or out of sight.
- A unit that fires ordnance may not charge in the Assault phase.

Example profile: name Battle cannon, range 72, S 8, AP 3, type Ordnance 1, Large Blast

See also: Blast weapons, Vehicles shooting, Armour penetration, Vehicle damage tables, Scatter dice.

### Blast weapons

Roll to hit as normal; on a hit, place the Blast marker over the target unit with one model under the hole. *(p. 30)*

- Models whose bases are completely covered are hit automatically. Partially covered models are hit on a 4+.
- A miss has no effect at all.
- Casualties may be removed from anywhere in the unit, not only from under the marker.
- Several blast weapons are resolved one marker at a time, removing casualties before placing the next.
- This rule is for non-ordnance blasts. Ordnance uses weapons.ordnance.

See also: Large blasts, Remove casualties.

### Large blasts

There are two Blast marker sizes; ordnance normally uses the large one and other blast weapons the normal one. *(p. 30)*

- A non-ordnance weapon noted as using the large marker gains no other ordnance benefits.
- Ordnance firing ammunition without the large marker keeps all its ordnance benefits.

### Gets Hot

On a to-hit roll of 1 the weapon overheats; the firing model itself must pass an armour save or take a wound. *(p. 30)*

- A weapon firing several shots overheats on a wider range of rolls, equal to the number of shots (two shots, 1 or 2; three shots, 1, 2 or 3).
- A shot can both hit and overheat; the hit is still resolved.
- Weapons mounted on vehicles never overheat.

Example profile: name Plasma gun, range 24, S 7, AP 2, type Rapid Fire, Gets Hot

### Twin-linked

Re-roll a miss when rolling to hit. No extra shots, and the pair counts as a single weapon fired. *(p. 30-31)*

- Twin-linked template weapons instead re-roll to wound against each model hit, or re-roll armour penetration against vehicles.

See also: Re-rolls, Vehicles shooting.

### Melta

Roll an extra D6 for armour penetration against vehicles at half range or less. *(p. 31)*

Example profile: name Fusion blaster, range 12, S 8, AP 1, type Assault 1, Melta

See also: Armour penetration.

### Template weapons

No roll to hit. Place the template with its narrow end touching the firer's base; every model wholly or partly under it is hit. *(p. 31)*

- Cover as many models in the target unit as possible without touching any friendly model.
- Against a vehicle, cover as much of it as possible; the firer's position decides which armour facing is hit.
- Cover saves are ignored.
- Casualties need not come from under the template, but must be within range of the firer.
- Several template weapons in one unit are resolved one at a time.

Example profile: name Flamer, range Template, S 4, AP 5, type Assault 1

### Barrage weapons

Indirect fire. No line of sight is needed and the unit never tests for target priority. *(p. 31-32)*

- Place the Blast marker over the target unit with one enemy model under the hole and none of your own models under the marker (wrecks excepted).
- If the hole is inside minimum range or beyond maximum range, the shot misses automatically.
- Roll the Scatter dice and a D6 if the firer has line of sight; with no line of sight roll two D6 and use the higher. A HIT lands on target, an arrow shifts the marker that many inches.
- Scatter can land the shot out of range, out of sight, off the table or on your own troops.
- Cover saves are worked out from the centre of the marker, not from the firer.
- Barrage weapons are always pinning weapons.

Example profile: name Mortar, range G48, S 4, AP 6, type Heavy 1, Blast

See also: Pinning weapons, Multiple barrages, Line of sight.

### Multiple barrages

Several barrage weapons in one unit fire as a salvo around a single ranging shot. *(p. 32)*

- Place and scatter the first marker as normal.
- Roll a Scatter dice for each further marker. On an arrow, place it touching the ranging marker in that direction.
- On a HIT, the firer places it touching any marker of the salvo already on the table.

### Ordnance barrages

Use the barrage procedure to see where the shot lands, with all the benefits of ordnance when it hits. *(p. 32)*

- May not be fired from a moving vehicle.
- The Pinning test they cause is taken at -1 Leadership.

See also: Barrage weapons, Ordnance weapons, Pinning weapons.

### Pinning weapons

A unit that takes casualties from one enemy unit's pinning weapons must pass a Leadership test or be pinned. *(p. 32)*

- A pinned unit may not move, shoot, assault or take any other action in its following turn.
- A unit can be made to take several Pinning tests in one turn.
- A pinned unit does not take the Morale check for 25% shooting casualties.
- If a pinned unit is assaulted, the pinning ends at once and it fights normally.

See also: Leadership tests, Morale check for shooting casualties.

### Sniper weapons

Hit on 2+ whatever the firer's BS and wound on 4+ whatever the target's Toughness. *(p. 32)*

- Against vehicles roll 2D6 for armour penetration, with nothing added for Strength.

Example profile: name Sniper rifle, range 36, AP 6, type Heavy 1, Sniper

See also: Armour penetration.

### Rending weapons

A to-hit roll of 6 wounds automatically and allows no armour save. *(p. 32)*

- Against a vehicle, an armour penetration roll of 6 adds one further D6 to the total. Only one extra dice is ever added.

See also: Armour penetration, Close combat weapons.

### Lance weapons

Treat any vehicle Armour Value above 12 as 12. *(p. 32)*

Example profile: name Bright lance, range 36, S 8, AP 2, type Heavy 1, Lance

See also: Armour penetration.

## Assault Phase

*Rulebook pp. 36-46*

**Sequence**

1. Declare charges
2. Move charging units
3. Engaged and locked (Who strikes first, Number of attacks)
4. Roll to hit (Roll to wound, Saves in close combat, Removing close combat casualties)
5. Determine assault results
6. Loser checks morale
7. Sweeping advance (Consolidation)
8. Pile-in moves

### Assault phase order

First declare and move all charges, one unit at a time; then resolve each close combat in full, one after another. *(p. 36)*

- The player whose turn it is chooses the order in which combats are resolved.
- Both sides fight in every combat, whoever's turn it is.

### Declare charges

In your own Assault phase, any unit not already in close combat may charge an enemy unit that at least one of its models can reach. *(p. 36)*

- Assault range is 6" unless a rule says otherwise. The unit assaults at the speed of its slowest model.
- A unit that fired in the Shooting phase may only charge the unit it shot at.
- An infantry unit may not charge at all if it fired pistols twice, fired rapid fire weapons, or stayed stationary to fire heavy weapons.
- A unit may charge several enemy units only if it can reach them all while keeping coherency. It names a primary target and engages that first; if it shot, the unit it shot at must be engaged first.
- Units that are falling back or pinned may not charge.
- Some units must charge if they can; their own rules say so.

See also: Weapon types at a glance, Fall back, Pinning weapons.

### Move charging units

Chargers must engage as many enemy models as possible with as many of their own models as can reach. *(p. 37-38)*

- Move first the model that needs the least movement to reach the enemy, by the shortest route, into contact with the nearest enemy model.
- Then move the rest in any order. Each must end in coherency with a model of its unit that has already moved.
- Priority for each model: contact an enemy model nobody is fighting yet; failing that, an enemy model already in contact; failing that, get within 2" of a friendly model that is engaged; failing that, simply keep coherency.
- Models may not move through other models or through gaps narrower than their base, and may not come within 1" of enemy units they are not charging.
- Difficult and dangerous terrain affect the Assault move exactly as in the Movement phase.
- If no model can reach the target, the charge does not happen and no models are moved.

See also: Difficult Terrain test, Dangerous Terrain test, Unit coherency.

### Engaged and locked

A model is engaged if it is in base contact with an enemy, or within 2" of a model of its own unit that is; its whole unit is then locked in combat. *(p. 38)*

- Only engaged models attack, and only engaged models can be hit, wounded or removed.
- Majority Weapon Skill and Toughness are counted among engaged models only.
- Locked models that are not engaged cannot fight this round but may pile in afterwards.

See also: Pile-in moves.

### Who strikes first

Models attack in descending Initiative order; equal Initiative strikes simultaneously. *(p. 39)*

- A model killed before its Initiative step does not strike.
- A model only strikes if it is still engaged when its Initiative step comes.

### Cover in an assault

Models charged while in or behind cover fight at Initiative 10 in the first round of the combat. *(p. 39)*

- The bonus is only for models being charged, never for a unit that itself charges.
- Cover only counts if a straight line from the assaulting model to the defender, checked before chargers move, crosses it.
- Cover has no other effect in close combat and gives no saves there.

See also: Assault grenades.

### Assault grenades

Grenades change the Initiative or charge bonuses of an assault; their damage is assumed to be part of the unit's normal attacks. *(p. 39)*

| Grenade | Effect |
|---|---|
| Frag | Models charging an enemy in or behind cover also fight at Initiative 10, so they strike simultaneously with the defenders |
| Plasma | Cover gives the defenders no Initiative bonus; fight in normal Initiative order |
| Photon | Models charging a unit equipped with them gain no bonus Attack for charging, but keep other charge abilities |

### Number of attacks

Each engaged model makes the Attacks on its profile, plus bonuses. *(p. 40)*

- +1 Attack in the turn the model charged.
- +1 Attack for fighting with two single-handed weapons (a close combat weapon and/or pistol in each hand), in every round. Never more than +1 however many weapons.

See also: Two weapons.

### Two weapons

Two single-handed weapons give +1 Attack; only one special weapon's effect can be used at a time. *(p. 40, 46)*

- A model with two different special weapons chooses which one it strikes with; the other only counts as the additional weapon.
- A lightning claw only gains the extra Attack from a second lightning claw.

### Roll to hit

Roll a D6 per attack, comparing the attacker's Weapon Skill with the opponent's. *(p. 40, 42)*

- Each attacker uses its own Weapon Skill.
- The opponent's Weapon Skill is that of the majority of the enemy's engaged models, or the lowest if there is no majority.

| When | Roll needed |
|---|---|
| attacker WS > opponent WS | 3+ |
| opponent WS >= attacker WS and opponent WS <= 2 x attacker WS | 4+ |
| opponent WS > 2 x attacker WS | 5+ |

### Roll to wound

Use the Damage Chart with the attacker's own Strength against the majority Toughness of the enemy's engaged models. *(p. 41)*

- Weapons do not change Strength unless their rules say so.
- With no majority Toughness, use the lowest. Majority is recalculated at each Initiative step.
- Models with different Strengths roll separately.

See also: Roll to wound, Close combat weapons.

### Saves in close combat

Armour saves are taken as normal unless the attack says otherwise; there are no cover saves in close combat. *(p. 41)*

- Invulnerable saves may still be taken against attacks that allow no armour save.
- If one Initiative step causes at least one wounding hit for every engaged model, the attacker nominates one engaged model to take the first save.

See also: Invulnerable saves, Torrent of fire.

### Removing close combat casualties

The owning player removes casualties from among the engaged models, keeping the unit in coherency where possible. *(p. 41)*

- Wounds beyond the number of engaged models are lost.
- Who is engaged is checked at the start of each Initiative step, so slower models can lose their chance to attack.
- All the shooting rules for casualties and multi-Wound models also apply.

See also: Remove casualties, Models with more than one Wound.

### Determine assault results

The side that inflicted more unsaved wounds wins the combat; equal wounds is a draw and the fight continues next turn. *(p. 43)*

- Saved wounds do not count, nor do wounds beyond a model's Wounds characteristic.
- Massacre: a side that wipes out the enemy wins automatically, whatever its own losses.

### Loser checks morale

Every unit on the losing side takes a Morale check; failure means it falls back, success means the combat carries on. *(p. 43)*

See also: Morale checks, Fall back.

### Sweeping advance

When a unit falls back from combat, each side rolls a D6 and adds Initiative; if the winner's total is equal or higher, the fleeing unit is destroyed. *(p. 43)*

- Use the unmodified Initiative on the profile; for mixed units the majority value, or the lowest if there is no majority.
- If the falling back unit's total is higher it breaks off and makes a Fall Back move.
- A unit caught by a sweeping advance is removed at once. No save or special rule can prevent it. This counts as a Massacre.
- No sweeping advance is possible if the fleeing unit has no models in base contact with the victor, or if the victor is still engaged with other enemy units that are not falling back.
- Some troops, such as Terminators, may never sweeping advance and only consolidate.

See also: Consolidation, Fall back.

### Consolidation

The victors of a combat may move up to 3" in any direction; after a Massacre they move D6" instead. *(p. 44)*

- The move ignores difficult terrain and causes no Dangerous Terrain tests.
- It may not be used to embark on a transport.
- It may be used to contact a new enemy unit and lock it in combat. The unit must keep coherency and gets no charge bonus next turn.
- A unit that consolidates into another combat still to be resolved this phase does not count as engaged until the next Assault phase.
- Catching a unit that fell back 3" or less this way is a new assault on a falling back unit.

See also: Assaulted while falling back.

### Pile-in moves

At the end of every Assault phase, locked models that are not engaged must move up to 6" to reach enemies from the same combat. *(p. 44)*

- Move as for chargers, but ignoring difficult and dangerous terrain. The player whose turn it is moves first.
- A pile-in may not contact units outside the combat.
- A locked unit makes no moves except pile-ins, and does not move in the Movement phase.
- If pile-ins cannot bring any models into the fight, the combat ends and both sides may consolidate.

### Shooting into and out of close combat

Units locked in combat may not shoot and may not be chosen as targets. *(p. 44)*

- Blast markers and templates may not be placed over locked models, but a shot that scatters onto them affects friend and foe alike.
- Locked units ignore Morale checks and Pinning tests caused by shooting.

### Multiple combats

When a unit fights more than one enemy unit, attacks are split by position and the result is worked out for each side as a whole. *(p. 45)*

- A model in base contact attacks a unit it is in base contact with.
- An engaged model not in base contact attacks a unit that a friendly model within 2" of it is in base contact with.
- Add up all wounds by each side to find the winner. Every unit on the losing side checks morale.
- A winning unit can only sweeping advance or consolidate if every unit it is locked with falls back or is destroyed.
- Each sweeping unit rolls once and compares its total with each fleeing unit's total, destroying every unit it equals or beats.

### Close combat weapons

Close combat weapons modify how a model's attacks wound or which saves apply. A model may always choose to attack normally instead. *(p. 46)*

- A force weapon kill counts only the wounds actually inflicted when working out who won. It uses up the psyker's power for the turn and has no special effect on targets without Wounds.
- The power fist's Initiative 1 ignores all bonuses from cover, grenades, wargear or special rules.

| Weapon | Effect |
|---|---|
| Close combat weapon | No Strength bonus. A sword, pistol or similar hand weapon counts toward the two-weapon bonus. A plasma pistol counts, with no other benefit |
| Heavy close combat weapon | The best armour save usable against it is 4+ (Ork choppa, chainaxe) |
| Power weapon | Ignores armour saves |
| Lightning claw | Ignores armour saves; re-roll failed rolls to wound |
| Force weapon | Power weapon. If it wounds, the psyker may take a Psychic test against one wounded opponent; if passed, that model is slain outright |
| Power fist or claw | Doubles the user's basic Strength (maximum 10, other bonuses added after doubling); ignores armour saves; always strikes at Initiative 1 |
| Thunder hammer | As a power fist. A model wounded but not killed strikes at Initiative 1 in the next Assault phase; a vehicle hit also suffers Crew Shaken |
| Witchblade | Wounds on 2+ whatever the Toughness; armour saves as normal; against vehicles triples the user's Strength (maximum 10) |
| Rending | A to-hit roll of 6 wounds automatically with no armour save; against vehicles a penetration roll of 6 adds one further D6 |
| Poisoned | Wounds on a fixed roll, normally 4+ (2+ for the most lethal), ignoring Strength and Toughness |

See also: Psychic powers, Assaulting vehicles, Damage results, Rending weapons.

## Morale

*Rulebook pp. 47-49*

### Morale checks

A Morale check is a Leadership test (2D6, equal to or under Leadership); a unit that fails falls back at once. *(p. 47)*

- Insane heroism: a roll of 2 always passes, whatever the modifiers.
- A unit can be made to take several Morale checks in one turn.
- "Automatically passes Morale checks" and "automatically passes all Leadership tests" are different. The first still tests for Pinning and Last Man Standing.

| Trigger | When tested | Modifiers |
|---|---|---|
| 25% or more casualties from shooting in one Shooting phase | End of the Shooting phase | -1 if below 50% of starting strength |
| Losing a close combat | Once the combat result is known | -1 if below 50% of starting strength; plus the outnumbering modifier |
| Tank Shock | Once the vehicle has moved | -1 if below 50% of starting strength |

See also: Leadership tests, Outnumbering in close combat, Fall back, Tank Shock.

### Morale check for shooting casualties

The 25% is counted against the unit's strength in models at the time, across a single Shooting phase. *(p. 47)*

- Not taken by units already falling back, pinned, or locked in close combat.

See also: Morale check for shooting casualties, Pinning weapons.

### Outnumbering in close combat

A losing side that is outnumbered takes its Morale check at a penalty; only the largest penalty applies. *(p. 48)*

- Count every model in the opposing units after casualties, not only the engaged ones.
- A vehicle with a Weapon Skill counts as 10 models if its front armour is 12 or more, 5 models if it is 11 or less.
- A monstrous creature counts as 10 models.
- Any other model with more than one Wound counts as models equal to the Wounds on its profile.

| Losing side is | Modifier |
|---|---|
| Outnumbered | -1 |
| Outnumbered 2:1 or more | -2 |
| Outnumbered 3:1 or more | -3 |
| Outnumbered 4:1 or more | -4 |

### No Retreat!

A unit that cannot fall back from a lost combat (Fearless and similar) and is outnumbered 2:1 or more takes extra wounds instead. *(p. 48)*

- Saves may be taken against these wounds as normal.
- A walker in this position instead suffers one glancing hit when outnumbered 2:1 or more.
- Only applies if the unit actually lost the combat.

| Outnumbered by | Extra wounds |
|---|---|
| 2:1 | 1 |
| 3:1 | 2 |
| 4:1 or more | 3 |

See also: Fearless, Walkers in an assault.

### Fall back

A unit that fails a Morale check moves 2D6" straight toward its own table edge, and again in each of its Movement phases until it regroups or leaves the table. *(p. 48)*

- It heads for the closest point of its own table edge, or of the edge it deployed on or entered from.
- Models stay inside the corridor defined by the unit's outermost models and must end in coherency if possible.
- Moving into, out of or through difficult terrain halves the distance rolled.
- A falling back unit may still shoot, counting as moving.
- A character may not join or leave a unit that is falling back.

### Assaulted while falling back

A falling back unit that is assaulted must test to regroup at once, before chargers move, with no modifiers. *(p. 48)*

- Even units not normally allowed to regroup may make this test.
- Pass, and it regroups and fights the combat normally. Fail, and it is destroyed.
- The same applies when an enemy consolidates into a falling back unit.

See also: Regrouping, Consolidation.

### Trapped

A unit that cannot make its full Fall Back move in any direction without doubling back is destroyed. *(p. 48)*

- It may move around impassable terrain and models by the shortest route to its base line.
- Enemy models that fought the unit in close combat this turn do not count as blocking; friendly models do.

### Falling back and pinning

A falling back unit can still be pinned. While pinned it does not move and cannot regroup (unless charged); afterwards it resumes falling back. *(p. 49)*

See also: Pinning weapons.

### Last Man Standing

A unit reduced to a single model takes a Leadership test at the start of each of its turns and falls back if it fails. *(p. 49)*

- Units that began the battle as a single model never take this test.
- Independent characters never take it.

### Regrouping

At the start of its Movement phase a falling back unit may take a Leadership test to regroup, if it meets three conditions. *(p. 49)*

- Conditions: at least 50% of its original strength remains; no enemy within 6"; the unit is in coherency.
- +1 Leadership if no enemy unit is in line of sight.
- On a pass the unit does not move further that phase, except to consolidate. It may shoot (counting as moved) and assault that turn.
- On a fail, or if it may not test, it falls back another 2D6".
- A unit forced to regroup outside its own turn (by being assaulted) acts normally in its next turn.

### Leaving the battle

As soon as one model of a falling back unit reaches the table edge, the whole unit is removed and cannot return. *(p. 49)*

## Characters

*Rulebook pp. 50-52*

### Kinds of character

Upgrade characters are squad leaders who are simply part of their unit; independent characters are single models that act as units and can join other units. *(p. 50)*

- The character rules apply only to independent characters.
- A model that always fights alone as a unit of one is not automatically an independent character; its codex entry says if it is.

### Characters moving

Independent characters move as their unit type and all have the Move Through Cover and Skilled Rider special rules. *(p. 50)*

- The benefit does not extend to a vehicle carrying them.

See also: Move Through Cover, Skilled Rider.

### Joining and leaving units

An independent character joins a unit by moving within 2" of it in the Movement phase and declaring it; he leaves by moving out of coherency. *(p. 50)*

- Joining and leaving happen only in the Movement phase.
- The combined unit moves and assaults at the speed of its slowest model.
- A character may not join another lone character to form a unit.
- He may not join or leave a unit that is falling back, and may not leave a pinned unit.
- Special rules are not shared between character and unit unless the rule itself says so. Some unit rules are lost when a character without them joins.

See also: How universal special rules work, Unit coherency.

### Characters as leaders

A unit uses a joined character's Leadership for its tests when it is better than its own. *(p. 51)*

- Characters never take Last Man Standing tests.

See also: Last Man Standing.

### Retinues

A character fielded with a retinue or bodyguard may not leave it to join another unit while any of it survives. *(p. 51)*

### Characters and shooting

A character who has joined a unit cannot be picked out as a target; a lone character can only be targeted if he is the closest target. *(p. 51)*

- A character who is a monstrous creature can always be targeted, unless he has joined a unit of monstrous creatures or a unit whose rules protect him.
- A character with a unit must fire at the same target as the unit.

See also: Target priority.

### Characters in close combat

A character is treated as a separate unit in close combat, using the multiple combat rules. *(p. 51)*

- If his unit charges, he must charge too.
- He only fights if he is himself in base contact with an enemy; being within 2" of a friendly model is not enough.
- Only enemies engaged with the character can attack him or be hurt by him.
- Wounds inflicted on the unit never carry over onto the character.
- He is locked in combat for as long as his unit is.

See also: Multiple combats.

### Special characters

Named heroes with fixed profiles; their entries usually restrict them to certain army sizes or require the opponent's consent. *(p. 52)*

### Psychic powers

To use a power, a psyker takes a Psychic test, rolling equal to or under his Leadership on 2D6. *(p. 52)*

- Fail, and the power cannot be used that turn.
- Unless stated otherwise, powers follow the shooting rules (line of sight, one target unit) and most are used instead of shooting.
- Some powers, often minor ones, take effect in other phases; the codex entry says when.

See also: Perils of the Warp.

### Perils of the Warp

On a Psychic test roll of 2 or 12, the psyker takes one automatic Strength 6 hit with no save of any kind. *(p. 52)*

- On a roll of 2 the power still works.

## Unit Type Rules

*Rulebook pp. 53-57*

| Type | Move | Assault move | Fall back | Difficult terrain |
|---|---|---|---|---|
| Infantry | 6" | 6" | 2D6" | Roll 2D6, move up to the higher |
| Bikes | 12" | 6" | 3D6" | Not slowed; Dangerous Terrain test per model |
| Jetbikes | 12" | 6" | 3D6" | Fly over freely in the Movement phase; Dangerous Terrain test if moving through it |
| Monstrous creatures | 6" | 6" | 2D6" | As infantry, may re-roll the dice |
| Jump infantry | 12" (or 6" on foot) | 6" | 3D6" | Ignored when jumping; Dangerous Terrain test if the move ends in it |
| Jet pack infantry | 6" plus 6" in the Assault phase | 6" | 3D6" | As jump infantry |
| Artillery | 6" | May not charge | 2D6" | As infantry; guns also take Dangerous Terrain tests |
| Beasts and cavalry | 6" (may use Fleet) | 12" | 3D6" | As infantry; a slowed charge doubles the dice result |

### Bikes

Non-vehicle models that move up to 12", ignore the slowing effect of difficult terrain and add +1 to Toughness. *(p. 53)*

- Each model entering or moving through difficult terrain takes a Dangerous Terrain test, in the Movement and Assault phases.
- Each bike fires one weapon per rider (an attack bike with driver and gunner fires two).
- Rapid fire weapons may fire once up to maximum range even if the bike moved.
- Bikes may fire rapid fire and heavy weapons on the move and still charge in the same turn.
- All bikes may use Turbo Boosters.
- The +1 Toughness does not count for Instant Death.
- Fall back 3D6".

See also: Turbo-boosters, Instant Death, Dangerous Terrain test.

### Jetbikes

As bikes, but in the Movement phase they may fly over units and difficult terrain without any test. *(p. 54)*

- A jetbike may end its move on top of difficult terrain; it then gets no cover save and counts as tall as the terrain for line of sight.
- Alternatively it may fly through Area Terrain to claim cover. It is not slowed, but each model takes a Dangerous Terrain test.
- In the Assault phase jetbikes cannot fly over difficult terrain. They are not slowed by it but take Dangerous Terrain tests.
- Shooting, +1 Toughness, Turbo Boosters and the 3D6" fall back are as for bikes.
- Eldar jetbikes: may always move 6" in the Assault phase even without assaulting, treating terrain as in the Movement phase.

See also: Bikes.

### Monstrous creatures

Huge creatures whose close combat wounds ignore armour saves and who shoot like weapons platforms. *(p. 55)*

- May re-roll the Difficult Terrain test.
- Automatically pass the Leadership test to shoot at a target other than the closest.
- May fire up to two weapons a turn, and move and fire heavy weapons.
- All wounds they inflict in close combat ignore armour saves.
- Against vehicles in close combat they roll 2D6 + Strength for armour penetration, unless a weapon rule already changes how they attack.
- Count as Size 3 and as Large Targets; count as 10 models for outnumbering.

See also: Firing at Large Targets, Outnumbering in close combat, Assaulting vehicles, Model height (Size).

### Jump infantry

May move up to 12" in the Movement phase, passing freely over models and terrain; otherwise they fight as infantry. *(p. 55)*

- Using the jump move is optional; they may move 6" as normal infantry instead.
- A jump move that ends in difficult terrain causes a Dangerous Terrain test.
- They assault 6" like infantry and are slowed by difficult terrain when they do.
- Fall back 3D6", passing over obstructions, with a Dangerous Terrain test if they end in difficult terrain.

### Jet packs

A jump infantry variant built for shooting - a 6" pack move in the Movement phase plus a free 6" move in the Assault phase. *(p. 55)*

- The Assault phase move is allowed even when the unit does not assault.
- May fire rapid fire weapons once up to maximum range after moving.
- May declare a charge after firing rapid fire weapons.

### Artillery

A unit of gun models and crew. The guns count as vehicles with Armour 10 and are destroyed by any glancing or penetrating hit. *(p. 56)*

- If all the crew are killed, the guns are removed too.
- The unit moves as infantry and needs at least one crewman per gun to move at all. Guns take Dangerous Terrain tests in difficult terrain.
- To fire a gun, a different crewman must be within 2" of each gun firing. Crew fire no other weapons while any gun remains.
- Unless firing a barrage, line of sight is needed from both the gun and a crewman within 2" of it. Range is measured from the gun.
- Shots at the unit are randomised per hit while both crew and guns remain: 1-4 hits the crew, 5-6 hits a gun. Blasts and templates hit whatever they cover.
- The unit may not charge while it has guns. In close combat only engaged crew fight; hits are randomised as above, and hit guns automatically if only guns are engaged.
- If forced to fall back, guns without a crewman each are destroyed. If the enemy can sweeping advance, the unit is automatically caught and destroyed.

See also: Armour penetration, Sweeping advance.

### Beasts and cavalry

Move as infantry but charge 12" and may use the Fleet special rule. *(p. 57)*

- A charge through difficult terrain rolls as for infantry and doubles the result.
- Fall back 3D6".
- Riders never dismount, and the profile already combines rider and mount.

See also: Fleet.

## Vehicles

*Rulebook pp. 58-73*

### Vehicle profile

A vehicle has a type, three Armour Values (front, side, rear) and a Ballistic Skill instead of the infantry characteristics. *(p. 58)*

- Armour Values usually run from 10 to 14, lowest at the rear.
- Transports also list a transport capacity, fire points and access points.
- Walkers, and a few other vehicles, also have Weapon Skill, Strength, Initiative and Attacks.

Example profile: name Leman Russ, type Tank, front 14, side 12, rear 10, BS 3

Example profile: name Dreadnought, type Walker, front 12, side 12, rear 10, WS 4, BS 4, S 6 (10), I 4

See also: Vehicle types, Armour penetration.

### Vehicle types

The types are Fast, Tank, Open-topped, Skimmer and Walker, and a vehicle can combine several. *(p. 58-60)*

| Type | Effect |
|---|---|
| Fast | Moves up to 24"; fires more on the move; may not mount ordnance |
| Tank | May Tank Shock |
| Open-topped | +1 on every damage roll against it; Vulnerable to Blasts/Templates; passengers embark and disembark anywhere within 2" and all may fire |
| Skimmer | Ignores terrain when moving; hard to penetrate when moving fast |
| Walker | Moves, charges and fights in close combat like infantry |

See also: Vehicle movement, Tank Shock, Open-topped vehicles, Skimmers moving fast, Walkers in an assault.

### Vehicle movement

Most vehicles move up to 12" in the Movement phase; Fast vehicles up to 24"; walkers 6" plus a 6" charge, like infantry. *(p. 61)*

- Vehicles pivot on the spot as often as they like while moving, at no cost, and may mix forward and reverse.
- Only walkers move in the Assault phase.
- Roads: a vehicle (not a walker or skimmer) that spends its whole move on a road and does nothing else that turn adds 6" to its maximum speed.

### Vehicles and terrain

A vehicle entering, leaving or crossing difficult terrain takes a Dangerous Terrain test - one D6 if it moved up to 6", two D6 if it moved further. *(p. 61)*

- Any roll of 1 immobilises the vehicle where it is (just outside the terrain if it was entering). Two 1s destroy it.
- Skimmers ignore terrain and may end their move over difficult or impassable terrain, but not over models. A mobile skimmer never counts as obscured by terrain it hovers over.
- Walkers treat difficult terrain as infantry do (roll two D6, move up to the higher). A walker that fails a Dangerous Terrain test is immobilised.
- Terrain may be classed as difficult, dangerous or impassable for vehicles only.

See also: Difficult Terrain test, Dangerous Terrain test.

### Transport vehicles

A transport carries one infantry unit, plus any independent characters with it, up to its transport capacity. *(p. 62)*

- Only infantry may embark unless the vehicle's rules say otherwise; some models are barred from some transports.
- A dedicated transport, bought as a unit option, may only carry the unit it was bought for and characters who have joined it.
- A unit is either wholly embarked or not embarked; it can never be split between transports.

See also: Embarking and disembarking, Force Organisation chart.

### Embarking and disembarking

Units embark or disembark only in the Movement phase, with every model within 2" of an access point, and never both voluntarily in one player turn. *(p. 62)*

- Embarking: if the vehicle already moved, it may not move further. If it has not moved, it may move normally once the unit is aboard.
- Disembarking after the vehicle moved: the unit only deploys within 2" of the access points, and the vehicle moves no further. No disembarking at all if the vehicle moved more than 12".
- Disembarking before the vehicle moves: the unit then moves normally and the vehicle may move off at full speed.
- Models may not disembark within 1" of an enemy. Models forced out with no room to deploy are killed.
- A unit that disembarked may shoot, counting as moved.
- It may only assault that turn if the vehicle is open-topped, is a Land Raider or variant, or had not moved before the unit got out.

### Vehicles shooting

A vehicle fires with its own BS at one target unit; how many weapons it may fire depends on its type and how far it moved. *(p. 63-64)*

- Weapon classes: defensive (Strength 6 or less), main (Strength 7 or more), ordnance and ordnance barrage. A weapon with variable Strength is classed by the Strength used that turn.
- Vehicle-mounted rapid fire and heavy weapons always count as stationary.
- Vehicles automatically pass the Leadership test to shoot a target other than the closest.
- Line of sight is traced from each weapon mounting. Walker weapons have a 180-degree forward arc; fixed weapons a 90-degree arc.
- Turrets turn freely. A vehicle that did not move may pivot in the Shooting phase and still count as stationary.

| Vehicle | Stationary | Moved up to 6 | Moved up to 12 | Moved over 12 |
|---|---|---|---|---|
| Neither Fast nor Walker | All main and defensive, or 1 ordnance, or 1 ordnance barrage | 1 main and all defensive, or 1 ordnance | No weapons | n/a |
| Fast | All main and defensive | All main and defensive | 1 main and all defensive | No weapons |
| Walker | All main and defensive, or 1 ordnance, or 1 ordnance barrage | 2 main or defensive, or 1 ordnance | n/a | n/a |

See also: Ordnance weapons, Ordnance barrages, Twin-linked.

### Passengers firing

Passengers in a closed vehicle fire only from its fire points; everyone aboard an open-topped vehicle may fire. *(p. 64)*

- Passengers count as moving if the vehicle moved, and may not fire at all if it moved more than 12".
- If passengers fire from a closed vehicle and any of them has a save worse than 3+, the vehicle counts as open-topped to enemy shooting and assaults in the following player turn.

### Shooting at vehicles

Roll to hit as normal, then roll armour penetration for each hit against the Armour Value of the facing the shot comes from. *(p. 65)*

- Target priority applies as for any other unit, and a unit firing at a vehicle directs all its fire at it.
- Passengers forced out by your shooting may be shot by units that have not yet fired.
- A vehicle with a Weapon Skill that is engaged in close combat cannot be shot.
- If a Blast marker touches the vehicle but its central hole is not over it, the shot's Strength is halved, rounding down.
- Direct-fire blasts, ordnance included, always strike the facing toward the firer.
- A barrage with the hole over the vehicle strikes the side facing the firer; otherwise it strikes from the direction of the hole.

See also: Firing at Large Targets, Armour penetration.

### Armour penetration

Roll D6 + weapon Strength against the Armour Value. Lower has no effect, equal is a glancing hit, higher is a penetrating hit. *(p. 65-66)*

| Weapon | Effect |
|---|---|
| Ordnance | Roll two D6 and use the higher; penetrating hits use the ordnance table |
| AP 1 | A roll equal to the Armour Value is a penetrating hit |
| AP - | Can only ever score glancing hits |
| Melta | Extra D6 at half range or less |
| Sniper | 2D6 with nothing added for Strength |
| Rending | A roll of 6 adds one further D6 |
| Lance | Armour Values above 12 count as 12 |
| Monstrous creature in close combat | 2D6 + Strength |

See also: Vehicle damage tables, Obscured targets (hull down), Skimmers moving fast.

### Vehicle damage tables

Roll a D6 for each glancing or penetrating hit on the matching table. Add 1 to the roll against open-topped vehicles. *(p. 67)*

**Glancing hit**

| D6 | Result |
|---|---|
| 1 | Crew shaken |
| 2 | Crew shaken |
| 3 | Crew stunned |
| 4 | Armament destroyed |
| 5 | Immobilised |
| 6 | Vehicle destroyed |

**Penetrating hit**

| D6 | Result |
|---|---|
| 1 | Crew stunned |
| 2 | Armament destroyed and crew stunned |
| 3 | Immobilised and crew stunned |
| 4 | Vehicle destroyed |
| 5 | Vehicle destroyed |
| 6 | Vehicle explodes |

**Ordnance penetrating hit**

| D6 | Result |
|---|---|
| 1 | Crew stunned |
| 2 | Armament destroyed and crew stunned |
| 3 | Immobilised and crew stunned |
| 4 | Vehicle destroyed |
| 5 | Vehicle explodes |
| 6 | Vehicle annihilated |

See also: Damage results, Open-topped vehicles.

### Damage results

What each result on the damage tables does. *(p. 67)*

- Shaken and stunned results are not cumulative; several still cost only the next turn.
- A vehicle that is already immobilised with no Strength 4+ weapons left is destroyed by a further Immobilised or Armament destroyed result.
- An immobilised skimmer crashes and is destroyed if it moved more than 6" in its last turn or is over difficult or impassable terrain. Otherwise it lands and stops counting as a skimmer.
- Other vehicles are unaffected by an explosion. Crew are lost with their vehicle.

| Result | Effect |
|---|---|
| Crew shaken | The vehicle may not shoot next turn; passengers may not shoot from inside it |
| Crew stunned | The vehicle may not move or shoot next turn; passengers may not shoot from inside it |
| Armament destroyed | The attacker picks one weapon of Strength 4 or more, which is destroyed. With none left, counts as Immobilised |
| Immobilised | May not move or pivot for the rest of the game; turrets still turn. Further results count as Armament destroyed |
| Vehicle destroyed | Becomes a wreck |
| Vehicle explodes | Removed. Models within D6" take a wound on 4+ (saves allowed). Replace with difficult ground |
| Vehicle annihilated | Removed. All passengers killed with no save. Models within 6" take a wound on 4+ (saves allowed) |

### Damage to passengers

Passengers must disembark at once if their transport is destroyed or takes any penetrating hit, and may be hurt or pinned doing so. *(p. 68)*

- Saves are allowed against these wounds.
- Entangled means the unit is treated as pinned, even if it could not normally be pinned.
- Once out, the passengers can be shot and assaulted as normal.

| What happened | Last move up to 6 | Last move over 6 |
|---|---|---|
| Penetrating hit, vehicle neither wrecked nor exploded | No wounds; Pinning test | Each passenger wounded on 4+; Pinning test |
| Vehicle wrecked or exploded | Each passenger wounded on 4+; unit entangled | Each passenger wounded on 4+, re-rolling any roll under 4; unit entangled |

See also: Pinning weapons, Embarking and disembarking.

### Wrecks

A wreck stays on the table, blocks line of sight as if intact and gives a 4+ cover save. *(p. 68)*

- It is difficult terrain for infantry.
- For vehicles it is difficult terrain if their front armour is higher than the wreck's, impassable otherwise.

### Open-topped vehicles

Add 1 to every damage roll, glancing or penetrating, made against an open-topped vehicle. *(p. 68)*

See also: Vulnerable to Blasts/Templates.

### Skimmers moving fast

Any hit that beats the Armour Value of a skimmer that moved more than 6" in its last Movement phase counts as a glancing hit, not a penetrating one. *(p. 69)*

- The skimmer must have ended its move more than 6" from where it started; circling does not count.
- Skimmers may always move over enemy models, with no effect on either.

See also: Damage results.

### Obscured targets (hull down)

Against an obscured vehicle, each penetrating hit is downgraded to a glancing hit on a D6 roll of 4+ by the vehicle's owner. *(p. 69)*

- A vehicle is obscured if at least half of the facing being shot at is hidden by terrain, other vehicles, wrecks, artillery or monstrous creatures.
- It is also obscured when the firer's view passes through Area Terrain taller than Size 1.
- Vehicles never get cover saves.

### Smoke launchers

Once per game, after moving, a vehicle may fire its smoke launchers; penetrating hits on it in the enemy's next Shooting phase count as glancing. *(p. 69)*

- The vehicle may not fire any weapon in the turn it uses smoke.
- Smoke may be used even when the crew are shaken or stunned.

### Tank Shock

In the Movement phase a tank may drive at enemy units; infantry in its path must move aside and take a Morale check. *(p. 70-71)*

- Declare the direction before moving. After one initial pivot the tank moves in a straight line.
- Models that would end under the tank move out of the way by the shortest distance, keeping coherency.
- An infantry unit that had to move models takes a Morale check and falls back if it fails.
- Enemy vehicles simply give way and take no test. One with equal or higher front armour, or that is immobilised, does not move and stops the tank 1" short.
- A tank cannot move over friendly models and may be unable to cross wrecks.

See also: Death or Glory, Morale checks, Wrecks.

### Death or Glory

A unit that passes its Tank Shock Morale check may have one model in the tank's path stand and make a single automatic hit against its front armour. *(p. 71)*

- The attack is one shot from a carried weapon or one close combat attack, grenades included. Only one attack, whatever the weapon or profile.
- If the result stuns, immobilises or destroys the tank, it stops in front of the model.
- Otherwise the model is killed outright, with no save of any kind, and the tank carries on.
- A walker may attempt it too, and is removed if it fails.

### Assaulting vehicles

Units charge a vehicle as they would any unit, but a vehicle without a Weapon Skill is never locked in combat. *(p. 71)*

- A skimmer that is not immobilised always counts as having moved more than 6".
- Each model attacks the facing that was in front of it when its charge began.
- Armour penetration is D6 + the attacker's Strength.
- Models make their normal number of attacks, including the charge bonus.
- There are no sweeping advances or consolidation moves after fighting a vehicle with no Weapon Skill.
- Models that assaulted such a vehicle are not locked and can be shot at; the vehicle may simply drive away or fire in its own turn.

| Target vehicle | To hit |
|---|---|
| Immobilised, or stationary in its previous turn | Automatic |
| Moved 6" or less in its previous turn | 4+ |
| Moved more than 6" in its previous turn | 6 |

See also: Grenades against vehicles, Armour penetration.

### Grenades against vehicles

A model using a grenade makes a single attack, whatever its Attacks or bonuses. *(p. 72)*

- Grenades can also be used for a Death or Glory attack.
- Against a walker a grenade only hits on a 6, unless the walker was already stunned or immobilised at the start of the Assault phase.

| Grenade | Armour penetration |
|---|---|
| Frag or photon | 4 + D6 |
| Krak | 6 + D6 |
| Melta bomb | 8 + 2D6 |
| Plasma | 5 + D6 |
| Tankbusta | 6 + (D6 x 2) |

### Walkers in an assault

Walkers fight like infantry, but every hit on them rolls armour penetration against their front armour. *(p. 72-73)*

- Each roll on a damage table against a walker counts as one wound when working out who won.
- Walkers never take Morale checks. A combat a walker loses is treated as a draw, though No Retreat can still apply.
- An immobilised, shaken or stunned walker fights with one Attack fewer, to a minimum of 1.
- Walkers pile in like other models unless immobilised, and may only sweeping advance or consolidate if neither stunned nor immobilised.
- Vehicle weapons fired by a walker never stop it charging.

See also: No Retreat!, Dreadnought close combat weapons.

### Dreadnought close combat weapons

A Dreadnought close combat weapon doubles the walker's Strength (maximum 10) and ignores armour saves. *(p. 73)*

- Two such weapons give +1 Attack, lost if one of them is destroyed.
- If the weapon is destroyed the walker fights at base Strength and enemies take armour saves.

### Vehicles and morale

Vehicles never take Morale checks. *(p. 73)*

### Vehicle squadrons

A squadron is a unit of up to three vehicles that move at the same speed and stay within 4" of each other. *(p. 73)*

- Immobilised or stunned members must be kept within 4" or abandoned; abandoned vehicles count as destroyed.
- The squadron fires everything at one target, with weapons limited by the vehicle that moved furthest.
- Hits on a squadron are shared out evenly, starting with the nearest vehicle, before rolling penetration.
- In close combat each vehicle is attacked as a separate unit, using its own movement for the to-hit roll.
- A squadron of tanks Tank Shocks one vehicle at a time, all in the same direction and at the same speed. A unit that has passed one check from the squadron passes the rest automatically.

## Universal Special Rules

*Rulebook pp. 74-76*

### How universal special rules work

A unit has only the special rules listed for it. Rules are not shared between a unit and a joined character unless the rule says so. *(p. 74)*

See also: Joining and leaving units.

### And They Shall Know No Fear

Space Marines automatically pass tests to regroup, even below 50% strength, and are not destroyed by a sweeping advance. *(p. 74)*

- All other regrouping conditions still apply.
- A unit caught by a sweeping advance fights on, subject to No Retreat in that round.
- After regrouping the unit may move normally and does not count as having moved.

See also: Regrouping, Sweeping advance, No Retreat!.

### Counter-attack \*

When the unit is charged, its unengaged models must move up to 6" into base contact with the enemy. *(p. 74)*

- The move is an Assault move and is affected by terrain as normal.
- Counter-attacking models get no charge bonus but fight with all their attacks.
- Not allowed if the enemy arrived by a Consolidation move.

### Fearless

Never falls back, automatically passes every Morale check and can never be pinned. *(p. 74)*

- An independent character gains the rule while he is with a Fearless unit.
- A Fearless character loses it while he is with a unit that is not Fearless.

See also: No Retreat!.

### Feel No Pain

When the model loses a wound, roll a D6; on 4+ the wound is ignored. *(p. 74)*

- No roll against wounds that cause Instant Death.
- No roll against close combat attacks that allow no armour save (power weapons, power fists, Dreadnought weapons, rending hits and the like).

See also: Instant Death, Close combat weapons.

### Fleet \*

In a turn where it does not shoot (or use a power in place of shooting), the unit may move an extra D6" in the Shooting phase, ignoring difficult terrain. *(p. 74)*

- Printed under several names (Fleet of Foot, Fleet of Claw, Fleet of Hoof); all work the same way.

### Furious Charge

+1 Strength and +1 Initiative in a player turn in which the model charged. *(p. 74)*

- Does not affect sweeping advances.

### Hit & Run \*

At the end of the close combat the unit may leave it, moving 3D6" in a straight line in any direction. *(p. 74)*

- The move ignores the units it was locked with but may not contact any enemy.
- It succeeds automatically and cannot be caught by a sweeping advance. The enemy may consolidate.

### Infiltrate \*

In missions that use the Infiltrate special rule, the unit deploys using that rule; otherwise it deploys normally. *(p. 75)*

- Does not let a unit that should be in reserve deploy on the table.
- A unit bought with a transport vehicle loses the ability.

See also: Mission special rules.

### Move Through Cover

Roll one extra D6 for Difficult Terrain tests (normally three dice, keeping the highest). *(p. 75)*

See also: Difficult Terrain test.

### Night Vision / Acute Senses

Under the Night Fighting rules the unit may re-roll how far it can see, keeping the second result. *(p. 75)*

- As sentries they spot at double their Initiative in inches.
- A unit and a character who joins it share this rule while together.

See also: Mission special rules.

### Preferred Enemy

Always hits the named enemy on 3+ in close combat, whatever the Weapon Skills. *(p. 75)*

- No benefit against independent characters, monstrous creatures, or vehicles without a Weapon Skill.

### Scouts \*

Scouts always deploy at the start of the battle, and make a free normal move after deployment, before the roll for first turn. *(p. 75)*

- They deploy even in missions that would normally hold them in reserve (Escalation, for example).

### Skilled Rider

May re-roll Dangerous Terrain tests. *(p. 75)*

### Slow and Purposeful

Always moves as if in difficult terrain, always counts as stationary when shooting, and never gets the bonus Attack for charging. *(p. 75)*

### Small Targets

+1 to the unit's cover save when it is in cover. *(p. 75)*

- These are the Size 1 models.

See also: Model height (Size), Cover saves.

### Stealth

+1 to the unit's cover save when it is in cover. *(p. 75)*

See also: Cover saves.

### Stubborn

As Fearless, except the unit still tests for pinning. *(p. 75)*

- A character gains it by joining a Stubborn unit, and a Stubborn character gives it to the unit he leads.

See also: Fearless.

### Swarms

Swarms have both Small Targets and Vulnerable to Blasts/Templates. *(p. 75)*

See also: Small Targets, Vulnerable to Blasts/Templates.

### Tank Hunters

+1 to armour penetration rolls with any weapon, and automatic passes on Morale checks caused by Tank Shock. *(p. 76)*

See also: Armour penetration, Tank Shock.

### True Grit

The model counts its bolter as a bolt pistol in close combat, so it can claim the extra Attack for two weapons. *(p. 76)*

- A model doing so gets no bonus Attack for charging.
- Not usable with combi-weapons. Usable with storm bolters only by Grey Knights.

See also: Two weapons.

### Turbo-boosters \*

Bikes and jetbikes may move up to 24" in the Movement phase instead of acting normally. *(p. 76)*

- That turn they may not enter difficult terrain, shoot, assault or move in the Assault phase.
- In the next enemy Shooting phase their armour save counts as an invulnerable save, provided they ended at least 18" from where they started.

See also: Bikes, Jetbikes.

### Vulnerable to Blasts/Templates

Against blast and template weapons, each hit on a vehicle counts as two hits and each unsaved wound on a non-vehicle counts as two wounds. *(p. 76)*

See also: Open-topped vehicles, Swarms.

### Mixed armour

When a unit has models with different saves, wounds are allocated to the majority armour type first. *(p. 76)*

- Count only models that could be casualties. On a tie, the worse armour counts as the majority.
- Once the majority type has a wound each, remaining wounds go to any other models, as the owner chooses.
- Wounds come in sets: all wounds from one enemy unit's shooting, or from one Initiative step of a combat.
- Within a set, every model must take one wound before any takes a second. Extra wounds wrap around, starting again with the majority type.
- A failed save removes a model with the armour type that was used for it.
- Against special attacks that ignore armour, the owner chooses who takes them, within the same order.

See also: Armour saves and Armour Piercing, More than one save.

\* Lost when an independent character without the rule joins the unit, or a character with it joins a unit without it.

## Organising a Battle

*Rulebook pp. 77-86*

**Sequence**

1. Choose forces
2. Prepare the battlefield
3. Standard missions
4. Deploying forces

### Choose forces

Both players pick armies from their codex army lists up to an agreed points limit; 1,500 points is the standard game. *(p. 77)*

- A model has a basic cost, increased by upgrades to its equipment or abilities.
- Every unit entry belongs to one of five categories: HQ, Elites, Troops, Fast Attack, Heavy Support.

See also: Force Organisation chart, Points values.

### Force Organisation chart

The chart sets the minimum and maximum number of selections from each category. Standard missions all use the same chart. *(p. 78)*

- One box is one selection from that part of the army list. A codex may let one selection contain several units.
- Dedicated transports come with their unit and use no slot of their own.
- Above 2,500 points the game is meant to use several detachments, each a separate army with its own chart; agree a maximum number.

| Category | Compulsory | Maximum |
|---|---|---|
| HQ | 1 | 2 |
| Troops | 2 | 6 |
| Elites | 0 | 3 |
| Fast Attack | 0 | 3 |
| Heavy Support | 0 | 3 |

See also: Transport vehicles, Chart choices with several units.

### Prepare the battlefield

About a quarter of the table should carry terrain, set up by mutual agreement, with a mix of types. *(p. 78-79)*

- A good mix is equal parts terrain that blocks line of sight and gives cover, terrain that only gives cover, and terrain that only blocks line of sight.
- On a 6' x 4' table that is roughly six features of about 12" x 12".
- When one player sets up the terrain, the other chooses table edge or quarter.

See also: Terrain types, Area Terrain.

### Standard missions

Five standard missions, chosen by agreement or by a D6 roll, each playable at Alpha, Gamma or Omega level. *(p. 80-83)*

- Level: agree it, or roll a D6. 1-2 Alpha, 3-4 Gamma, 5-6 Omega.
- Alpha uses no special rules. Gamma adds Infiltrate, Deep Strike, Dusk & Dawn and Victory Points. Omega adds those plus Escalation, Concealment and Random Game Length.
- All five last 6 turns; Omega games may run longer.
- Loot counters are placed alternately, not in impassable terrain and not within 12" of a table edge or another counter.
- A unit spread across two table quarters is placed in one of them at random.
- Reserves arrive from the owning player's own deployment edge.

| D6 | Mission | Objective | Alpha win condition | Deployment |
|---|---|---|---|---|
| 1 | Cleanse | Table quarters | Control most quarters: own scoring unit present, no enemy scoring unit | Opposite table quarters; not within 18" of the enemy or 6" of the table centre; lowest roller deploys first |
| 2 | Secure and Control | D3+2 Loot counters | Control most counters: own scoring unit within 6", no enemy scoring unit within 6" | Opposite long edges, within 12" of own edge; highest roller deploys first |
| 3 | Seek and Destroy | Annihilation | Most scoring units left | Opposite long edges, within 15" of own edge and not within 24" of the enemy; lowest roller deploys first |
| 4 | Recon | Enemy lines | Most scoring units entirely in the enemy deployment zone (15" deep) | As Seek and Destroy |
| 5 | Take and Hold | Field of battle | Most scoring units within 12" of the table centre | As Secure and Control |
| 6 | Winner of the Strategy roll chooses |  |  |  |

See also: Scoring units, Mission special rules, Victory Points, Strategy Ratings.

### Deploying forces

Players alternate deploying one unit at a time in a fixed order - Heavy Support, Troops, Elites, HQ, then Fast Attack - and then roll a D6 for the choice of first turn. *(p. 81-83)*

- Infiltrators are deployed after everything else. Any units entitled to a pre-game move then make it.
- A unit or character may be deployed inside a transport it is allowed to ride in.
- An independent character may be deployed already joined to a unit.
- Army rosters are secret by default, including what each transport carries.

See also: Infiltrate, Scouts, Chart choices with several units.

### Chart choices with several units

Everything bought as one Force Organisation selection is rolled for together, but its units may deploy or arrive separately. *(p. 81)*

- A squad need not start in, or arrive in, its transport.

### Scoring units

Only scoring units can hold objectives. Whether a unit scores depends on its type and its state at the end of the game. *(p. 80, 85)*

- For units of multi-Wound models, count wounds rather than models.
- An independent character always uses the character line, whatever his unit type.
- A squad, its transport and an attached character are each counted separately.

| Unit | Scores if | Half points to enemy if | Full points to enemy if |
|---|---|---|---|
| Non-vehicle unit | At least 50% strength | Below 50% strength | Destroyed, off the table or falling back |
| Vehicle | Mobile | Immobilised | Wrecked, exploded or annihilated |
| Dedicated transport | Never scores | Immobilised | Wrecked, exploded or annihilated |
| Vehicle squadron | At least 50% mobile | Less than 50% mobile | All wrecked, exploded or annihilated |
| Independent character | Never scores | Wounded | Dead, off the table or falling back |
| Artillery unit | At least 50% strength | Below 50% strength or all guns destroyed | Destroyed, off the table or falling back |

### Victory Points

At Gamma and Omega level the winner is decided by Victory Points, scored for enemy units damaged or destroyed and for the mission objective. *(p. 85-86)*

- A destroyed unit is worth its full points cost; a damaged one may be worth half (see battle.scoring-units).
- Table quarters: each quarter next to your deployment quarter is worth 25% of the points limit, the enemy's quarter 50%, your own nothing.
- Loot: each counter is worth the points limit divided by the number of counters.
- Enemy lines: the points cost of each of your scoring units entirely in the enemy deployment zone.
- Field of battle: the points cost of each of your scoring units entirely within 12" of the centre.
- Annihilation: the points cost of each scoring unit you have left.

| Vp difference as share of points limit | Result |
|---|---|
| Up to 10% | Draw |
| More than 10%, up to 50% | Solid Victory |
| More than 50%, up to 80% | Crushing Victory |
| More than 80% | Victorious Slaughter |

### Strategy Ratings

For a Strategy roll each player rolls D6s equal to his army's Strategy Rating and keeps the highest; the winner chooses the mission. *(p. 80)*

| Army | Rating |
|---|---|
| Space Marines | 3 |
| Witch Hunters | 3 |
| Alien Hunters | 3 |
| Daemonhunters | 3 |
| Craftworld Eldar | 3 |
| Necrons | 3 |
| Chaos Space Marines | 2 |
| Dark Eldar | 2 |
| Imperial Guard | 1 |
| Tyranids | 1 |
| Orks | 1 |
| Tau | 1 |
| Other armies | 1 |

Note: Armies converted from later editions need a rating assigned; the conversion guide will set one per faction.

### Mission special rules

Optional rules that missions switch on by level. *(p. 84-85)*

- A Deep Striking unit is destroyed if its first model scatters off the table. Models that cannot be placed 1" from the enemy, out of impassable terrain and on the table are destroyed.
- Barrage weapons may fire at targets they cannot see under Night Fighting or Concealment, adding an extra D6 to the scatter distance.
- Reserves must be rolled for and brought on as soon as they are available. A unit and its transport are rolled for together.

| Rule | Effect |
|---|---|
| Concealment | On the first turn, non-vehicle units deployed at the start can only be shot at if the firer passes the Night Fighting visibility check. Lost when the unit moves, shoots or uses a psychic power. Ignored on a turn that already uses Night Fighting |
| Deep Strike | Units allowed to do so start in reserve. On arrival place one model, roll the Scatter dice (arrow = scatter 2D6"), then place the rest in circles around it. They may not move or assault that turn, and shoot counting as moved |
| Dusk & Dawn | After deployment roll a D6: on a 1 Night Fighting applies on turn 1; on a 6 it applies on turn 6 and any later turns |
| Escalation | Always used with Reserves. Only basic infantry without dedicated transports deploy at the start; everything else is in reserve |
| Infiltrate | Infiltrators deploy last, anywhere more than 12" from the enemy and out of line of sight, or more than 18" away if they can be seen |
| Night Fighting | After choosing a target, roll 2D6 x 3 once per unit: that is the maximum range in inches at which it can fire. A unit whose target is beyond that range does not fire |
| Random Game Length | After the last scheduled turn roll a D6; on 4+ play another turn. Repeat each turn until the roll fails or three extra turns have been played |
| Reserves | Units held off the table. Roll for each Force Organisation selection at the start of each of your turns from turn 2: it arrives on 4+ on turn 2, 3+ on turn 3, 2+ from turn 4 |

See also: Infiltrate, Scouts, Night Vision / Acute Senses, Barrage weapons.
