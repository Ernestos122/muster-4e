# Learn to play: Warhammer 40,000 4th edition

A game is two armies, a table with terrain, and six game turns. In each game turn both players take a player turn, and every player turn runs the same three phases in the same order: move, shoot, assault. Read the path once, then keep the turn tracker open at the table.

Every step lists the rules it rests on; look them up in `rules/` or in the rules reference.

## Before the battle

Done once. Half an hour the first time, ten minutes after that.

**1. Agree a size and pick armies.** Agree a points limit, then each pick an army from one army list up to that limit.

- 1,500 points is the standard game. Every unit belongs to one of five categories - HQ, Elites, Troops, Fast Attack, Heavy Support.
- The standard chart needs 1 HQ and 2 Troops, and allows up to 2 HQ, 6 Troops and 3 each of Elites, Fast Attack and Heavy Support.
- A dedicated transport comes with its unit and uses no slot of its own.
- *First game:* Play Combat Patrol - at most 400 points, one Troops choice required, no model with more than 2 Wounds and no heavy tanks. It is meant for a 4' x 4' table and about forty minutes.

Rules: Choose forces (`battle.choose-forces`, p. 77); Force Organisation chart (`battle.force-organisation`, p. 78); Points values (`core.points-values`, p. 13); What Combat Patrol is (`patrol.overview`, p. 168, 182); Army limitations (`patrol.army-limitations`, p. 182)

**2. Set up the table.** Cover about a quarter of the table with terrain and agree what each piece is.

- Aim for a mix - some terrain that blocks line of sight and gives cover, some that only gives cover, some that only blocks sight.
- Agree for each piece whether it is clear, difficult or impassable, and for Area Terrain its height (Size 1 to 3). Settling this now avoids every argument later.
- If one player set up the terrain, the other picks the table edge or quarter.

Rules: Prepare the battlefield (`battle.terrain`, p. 78-79); Terrain types (`movement.terrain`, p. 16-17); Area Terrain (`movement.area-terrain`, p. 17); Model height (Size) (`core.model-height`, p. 7)

**3. Choose the mission.** Pick one of the five standard missions and a level, by agreement or by dice.

- The level decides how many extra rules are in play. Alpha uses none; Gamma adds Infiltrate, Deep Strike, Dusk & Dawn and Victory Points; Omega adds Escalation, Concealment and Random Game Length as well.
- To let the dice decide who picks, each player rolls dice equal to his army's Strategy Rating and keeps the highest.
- *First game:* In Combat Patrol the mission is fixed - destroy the other patrol while keeping your own losses down; the higher Victory Points total wins. In a standard game, start at Alpha level.

Rules: Standard missions (`battle.missions`, p. 80-83); Strategy Ratings (`battle.strategy-ratings`, p. 80); Mission special rules (`battle.mission-special-rules`, p. 84-85); Combat Patrol mission (`patrol.mission`, p. 183)

**4. Deploy the armies.** Take turns placing one unit at a time inside your deployment zone, in a fixed order.

- The order is Heavy Support, then Troops, Elites, HQ and last Fast Attack. The mission says where the zones are and who places first.
- A unit may start inside a transport it is allowed to ride in, and an independent character may start joined to a unit.
- Infiltrators go down after everything else.

Rules: Deploying forces (`battle.deployment`, p. 81-83); Chart choices with several units (`battle.chart-choices`, p. 81); Infiltrate (`usr.infiltrate`, p. 75); Scouts (`usr.scouts`, p. 75)

**5. Roll for the first turn.** Both players roll a D6. The higher roller chooses to go first or second.

- A game turn is one player turn for each side. Most games last six game turns.

Rules: First turn and game length (`core.first-turn`, p. 14); The turn (`core.turn`, p. 14)

## Your turn

Three phases, always in this order. Your opponent only rolls saves, fights back in close combat and takes morale checks.

### Start of your turn

**6. Regroup, reserves, lone survivors.** Deal with anything that happens before you move.

- Each of your units that is falling back tests to regroup if it is allowed to - at least half strength, no enemy within 6", in coherency. If it fails or may not test, it falls back another 2D6".
- A unit reduced to its last model takes a Leadership test or falls back.
- If the mission uses Reserves, roll for units that have not arrived yet.

Rules: Regrouping (`morale.regroup`, p. 49); Fall back (`morale.fall-back`, p. 48); Last Man Standing (`morale.last-man-standing`, p. 49); Mission special rules (`battle.mission-special-rules`, p. 84-85)

### Movement phase

**7. Move your units.** Move any, all or none of your units, one unit at a time. Infantry move up to 6".

- Finish one unit before you start the next.
- No model may move within 1" of an enemy model in this phase. Contact is only made by charging in the Assault phase.
- Remember which units moved - it decides what they can fire. If one model in a unit moves, the whole unit counts as having moved.

Rules: Moving units (`movement.summary`, p. 15); Movement distance (`movement.distance`, p. 15); Moving and shooting (`shooting.moving-and-shooting`, p. 22)

**8. Test for terrain.** A unit moving into, through or out of difficult terrain rolls 2D6 and may move up to the higher dice in inches.

- Once the dice are rolled the unit counts as having moved, even if you then leave it where it is.
- In dangerous terrain roll a D6 for every model moving through it. Each 1 is a wound with no save of any kind.

Rules: Difficult Terrain test (`movement.difficult-terrain`, p. 17); Dangerous Terrain test (`movement.dangerous-terrain`, p. 17); Moving up and down (`movement.up-and-down`, p. 17)

**9. Keep units together.** End each unit's move with no more than 2" between one model and the next.

- An independent character joins a unit by moving within 2" of it and saying so, and leaves by moving out of coherency. This only happens in the Movement phase.
- Passengers get in or out of a transport in this phase too, never both by choice in the same player turn.

Rules: Unit coherency (`movement.coherency`, p. 15-16); Joining and leaving units (`characters.joining`, p. 50); Embarking and disembarking (`vehicles.embarking`, p. 62)

**10. Things that move differently.** Bikes, jump infantry, monstrous creatures and vehicles follow the same sequence with their own distances.

- Most vehicles move up to 12", fast vehicles up to 24". How far a vehicle moved limits how many weapons it fires.
- A tank may drive straight at an enemy unit to force a Morale check (Tank Shock).

Rules: Bikes (`unit-types.bikes`, p. 53); Jump infantry (`unit-types.jump-infantry`, p. 55); Monstrous creatures (`unit-types.monstrous-creatures`, p. 55); Vehicle movement (`vehicles.movement`, p. 61); Tank Shock (`vehicles.tank-shock`, p. 70-71)

### Shooting phase

Repeat these steps for each unit that shoots, finishing one unit before starting the next.

**11. Pick a unit and its target.** The whole unit fires at one enemy unit. Shooting the closest enemy is free; anything else needs a Leadership test.

- Choose the target before you measure. If the Leadership test is failed, the unit fires at the closest enemy instead.
- A unit may declare it is hunting Large Targets - vehicles, artillery and monstrous creatures - and shoot the closest of those without a test.
- Units locked in close combat cannot shoot and cannot be shot at.

Rules: Who can shoot (`shooting.unit-fire`, p. 18); Target priority (`shooting.choose-target`, p. 19); Firing at Large Targets (`shooting.large-targets`, p. 19); Shooting into and out of close combat (`assault.shooting-and-combat`, p. 44)

**12. Check line of sight and range.** A model fires only if it can see the target unit and at least one target model is within its weapon's range.

- You can see up to 6" into Area Terrain and not through it. Vehicles and monstrous creatures block sight; ordinary infantry do not.
- Measure from each firer to the nearest model in the target unit. Firers out of range do not shoot.

Rules: Line of sight (`shooting.line-of-sight`, p. 20-21); Line of sight and Area Terrain (`shooting.area-terrain`, p. 21); Check range (`shooting.range`, p. 22)

**13. Count the shots.** The weapon's type and whether the unit moved decide how many shots it gets, and whether the unit can still charge this turn.

- Rapid Fire: 2 shots up to 12"; a unit that stayed still may instead fire 1 shot out to full range. No charge afterwards.
- Pistol: 1 shot up to 12" if the model moved, 2 if it stayed still. It may charge after firing once.
- Assault: the listed shots at full range, moving or not, and it may still charge.
- Heavy: the listed shots at full range, but infantry that moved cannot fire it at all. No charge afterwards.

Rules: Weapon types at a glance (`weapons.types`, p. 28-29); Rapid Fire weapons (`weapons.rapid-fire`, p. 29); Pistol weapons (`weapons.pistol`, p. 29); Assault weapons (`weapons.assault`, p. 29); Heavy weapons (`weapons.heavy`, p. 29); Vehicles shooting (`vehicles.shooting`, p. 63-64)

**14. Roll to hit.** Roll a D6 for each shot. The score needed is 7 minus the firer's Ballistic Skill.

- BS 3 hits on 4+, BS 4 on 3+. A 1 always misses.
- Template weapons make no roll to hit - every model under the template is hit. Blast weapons roll to hit first, then place the marker.

Rules: Roll to hit (`shooting.roll-to-hit`, p. 22); Blast weapons (`weapons.blast`, p. 30); Template weapons (`weapons.template`, p. 31); Twin-linked (`weapons.twin-linked`, p. 30-31)

**15. Roll to wound.** Roll a D6 for each hit, comparing the weapon's Strength with the target's Toughness.

- Equal Strength and Toughness wounds on 4+. Each point of Strength above makes it one easier (down to 2+), each point below one harder (up to 6+). Strength four or more below Toughness cannot wound.
- Against a vehicle, roll D6 + Strength against its Armour Value - equal is a glancing hit, higher is a penetrating hit - then roll on the damage table.

Rules: Roll to wound (`shooting.roll-to-wound`, p. 23); Shooting at vehicles (`vehicles.shooting-at-vehicles`, p. 65); Armour penetration (`vehicles.armour-penetration`, p. 65-66); Vehicle damage tables (`vehicles.damage-tables`, p. 67)

**16. Take saves.** The target's owner rolls a D6 for each wound and saves it on the model's Save or better, unless the weapon's AP beats the armour.

- If the AP is equal to or lower than the armour save, there is no armour save (AP 3 ignores a 3+ save).
- Cover gives its own save that AP does not affect - 5+ in woods, 4+ in ruins or behind walls. An invulnerable save can always be taken.
- A model makes only one save per wound; its owner picks the best one.

Rules: Armour saves and Armour Piercing (`shooting.saves`, p. 24); Cover saves (`shooting.cover-saves`, p. 25); Invulnerable saves (`shooting.invulnerable-saves`, p. 25); More than one save (`shooting.one-save`, p. 25)

**17. Remove casualties.** The owner of the target unit removes one model for each failed save, from among the models in range and in sight.

- He may keep his sergeant and special weapons alive as long as other models can be removed.
- If the shooting caused at least as many wounds as the target has models, the shooter picks one model that must take a save.
- A wound from a weapon with Strength at least double the model's Toughness kills it outright, however many Wounds it has.

Rules: Remove casualties (`shooting.remove-casualties`, p. 26-27); Torrent of fire (`shooting.torrent-of-fire`, p. 26-27); Models with more than one Wound (`shooting.multiple-wounds`, p. 27); Instant Death (`shooting.instant-death`, p. 27)

**18. End of the phase - morale.** Any unit that lost a quarter or more of its models to shooting this phase takes a Morale check.

- A Morale check is 2D6 against Leadership, at -1 if the unit is below half its starting strength. Failed, it falls back 2D6" toward its own table edge at once.
- A unit that took casualties from pinning weapons tests against being pinned.

Rules: Morale check for shooting casualties (`shooting.casualty-morale`, p. 27); Morale checks (`morale.morale-check`, p. 47); Morale check for shooting casualties (`morale.shooting-casualties`, p. 47); Fall back (`morale.fall-back`, p. 48); Pinning weapons (`weapons.pinning`, p. 32)

### Assault phase

First move every charge, then fight each combat to the end, one after another. Both sides fight, whoever's turn it is.

**19. Declare and move charges.** Any of your units within 6" of an enemy may charge it, unless its shooting this turn rules that out.

- A unit that shot may only charge the unit it shot at. Infantry that fired rapid fire or heavy weapons, or fired pistols twice, may not charge at all.
- Move the closest model into contact by the shortest route, then the rest, engaging as many enemy models as you can.
- If no model can reach, the charge does not happen.

Rules: Assault phase order (`assault.sequence`, p. 36); Declare charges (`assault.declare-charges`, p. 36); Move charging units (`assault.move-chargers`, p. 37-38)

**20. Work out who fights, and in what order.** A model fights if it is in base contact with an enemy, or within 2" of a friend who is. Models strike in Initiative order, highest first.

- Equal Initiative strikes at the same time. A model killed before its turn to strike does not strike.
- Models charged while in cover strike first, at Initiative 10, in the first round. Chargers with frag grenades strike at Initiative 10 too, so both sides strike together.

Rules: Engaged and locked (`assault.who-fights`, p. 38); Who strikes first (`assault.initiative`, p. 39); Cover in an assault (`assault.cover`, p. 39); Assault grenades (`assault.grenades`, p. 39)

**21. Roll attacks - hit, wound, save.** Each fighting model makes the Attacks on its profile, +1 if it charged this turn, +1 if it has two one-handed weapons.

- To hit, compare Weapon Skills - 3+ if yours is higher, 4+ if the enemy's is equal or up to double yours, 5+ beyond that.
- To wound, compare the attacker's own Strength with the enemy's Toughness, exactly as in shooting.
- Armour saves are taken as normal. There are no cover saves in close combat. Power weapons ignore armour saves.

Rules: Number of attacks (`assault.attacks`, p. 40); Two weapons (`assault.two-weapons`, p. 40, 46); Roll to hit (`assault.to-hit`, p. 40, 42); Roll to wound (`assault.to-wound`, p. 41); Saves in close combat (`assault.saves`, p. 41); Close combat weapons (`assault.special-attacks`, p. 46); Removing close combat casualties (`assault.casualties`, p. 41)

**22. Find the winner.** The side that caused more unsaved wounds wins the combat. Equal wounds is a draw and the fight goes on next turn.

- Every unit on the losing side takes a Morale check, with a penalty if it is outnumbered - -1, or -2, -3, -4 at two, three or four to one.
- Pass, and the combat continues in the next Assault phase.

Rules: Determine assault results (`assault.results`, p. 43); Loser checks morale (`assault.loser-morale`, p. 43); Outnumbering in close combat (`morale.outnumbering`, p. 48); No Retreat! (`morale.no-retreat`, p. 48); Multiple combats (`assault.multiple-combats`, p. 45)

**23. Run them down, consolidate, pile in.** If the loser breaks, both sides roll a D6 and add Initiative. If the winner's total is equal or higher, the fleeing unit is destroyed.

- If it gets away it falls back 2D6". The winners may then consolidate up to 3" (D6" if they wiped the enemy out).
- At the end of the phase, models locked in a combat that goes on move up to 6" to get into the fight.

Rules: Sweeping advance (`assault.sweeping-advance`, p. 43); Fall back (`morale.fall-back`, p. 48); Consolidation (`assault.consolidation`, p. 44); Pile-in moves (`assault.pile-in`, p. 44)

## Ending the game

After six game turns, see who holds the objective.

**24. Stop after turn six.** The game ends when both players have finished their sixth turn, unless the mission says otherwise.

- Omega level missions can run longer on a dice roll.

Rules: First turn and game length (`core.first-turn`, p. 14); Standard missions (`battle.missions`, p. 80-83)

**25. Count scoring units.** Only scoring units hold objectives - broadly, units still at half strength or more and vehicles that can still move.

- Dedicated transports and independent characters never score. A unit that is falling back at the end gives the enemy its full points.

Rules: Scoring units (`battle.scoring-units`, p. 80, 85)

**26. Work out the winner.** At Alpha level the mission's own condition decides it - most table quarters, most loot counters, most scoring units left and so on.

- At Gamma and Omega level add up Victory Points for enemy units destroyed or damaged and for the objective. A difference of up to a tenth of the points limit is a draw.

Rules: Standard missions (`battle.missions`, p. 80-83); Victory Points (`battle.victory-points`, p. 85-86)

## A first exchange, roll by roll

Ten Space Marines with bolters face a mob of twenty Ork Slugga Boyz across open ground, 16" apart. It is the Space Marine player's turn. The scores come from the profiles below.

| | WS | BS | S | T | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|
| 10 x Space Marine | 4 | 4 | 4 | 4 | 4 | 1 | 8 | 3+ |
| 20 x Ork Boy | 4 | 2 | 3 | 4 | 2 | 2 | 7 | 6+ |

- Boltgun: range 24", Strength 4, AP 5, Rapid Fire
- Slugga: range 12", Strength 4, AP 6, Pistol

**Space Marine turn - move.** The Marines advance 6" in the open. The Orks are now 10" away, inside the 12" at which a boltgun fires twice.

**Space Marine turn - shoot.** The Orks are the closest enemy, so no Leadership test is needed. Ten boltguns fire twice each.

- 20 dice. Space Marine BS 4: hits on 3+. Boltgun Strength 4 against Toughness 4: wounds on 4+. AP 5 against a 6+ save: no armour save. On average about 6.7 models are lost.

A mob of twenty that loses five or more has lost a quarter, so it takes a Morale check on Leadership 7 at the end of the phase. Orks then apply their own Mob Rule, which is how army rules sit on top of the core game.

Army rule in play: Ork Mob Rule (mob size check). When an Ork mob fails a Morale check or Pinning test, roll 2D6. If the result is no more than the number of Orks left in the mob, the test counts as passed.

**Space Marine turn - assault.** Boltguns are rapid fire weapons, so the Marines may not charge after firing them. Their turn ends.

**Ork turn - move and shoot.** Say thirteen Orks are left. They move 6" and are now 4" away. A slugga is a pistol - one shot each after moving, and the mob may still charge.

- 13 dice. Ork Boy BS 2: hits on 5+. Slugga Strength 4 against Toughness 4: wounds on 4+. AP 6 against a 3+ save: saved on 3+. On average about 0.7 models are lost.

**Ork turn - charge.** The Orks are within 6" and charge. Each Ork has 2 Attacks, +1 for charging, +1 for slugga and choppa together - four each. Marines have Initiative 4 against the Orks' 2, so the Marines strike first, with 1 Attack each - unless the Orks' Waaagh roll below doubles their Initiative to 4, when both sides strike together.

- 10 dice. WS 4 against WS 4: hits on 4+. Strength 4 against Toughness 4: wounds on 4+. Ork Boy save 6+. On average about 2.1 models are lost.

Army rule in play: The Power of the Waaagh!. When an Ork mob charges, roll 2D6 at the start of the Assault phase. If the result is no more than the number of Orks in the mob, every Ork in it doubles his Initiative for that Assault phase.

**Ork turn - the Orks strike back.** Say eleven Orks survive to strike - forty-four attacks. A choppa is a heavy close combat weapon, so the Marines' save can be no better than 4+.

- 44 dice. WS 4 against WS 4: hits on 4+. Strength 3 against Toughness 4: wounds on 5+. Space Marine save 3+, limited to 4+ by the weapon. On average about 3.7 models are lost.

Whoever caused more unsaved wounds wins. The loser takes a Morale check - if the Marines lost and are outnumbered they test at a penalty. If a unit breaks, both roll a D6 and add Initiative to see whether it is run down.

