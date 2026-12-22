# Chaos Daemons: Codex Chaos Daemons

A period army list for play under the 4th edition rules. Source: codex-chaos-daemons-4e. Strategy Rating 1. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Daemon** (p. 27). Every model in the army has this rule. It bundles four rules - Fearless, Invulnerable!, Daemonic Assault and Daemonic Rivalry - each recorded below.
- A Soul Grinder is a vehicle, so for it Daemon only means two things: it deploys like every other Daemon, and it ignores 'Shaken' and 'Stunned' damage results (p. 45).

**Fearless** (p. 27). Every model in the army is Fearless, exactly as the rulebook's universal special rule.

**Invulnerable!** (p. 27). Every model in the army has Eternal Warrior and so can never be killed outright by Instant Death. The Save printed on a Daemon's profile is an invulnerable save, not an armour save.
- A model that also has an armour save has it stated separately in its entry (Iron Hide gives 3+; a Chariot of Slaanesh gives 4+). The usual one-save rule then applies - the player uses the better save available.
- Recorded on each profile here as Sv (the printed value) with `invulnerable` repeating it, and `armour` where there is one.

**Daemonic Assault** (p. 27). The army never deploys. Every unit starts in reserve whatever the mission says, and the army arrives in two waves by Deep Strike - one on the Daemon player's first turn, the rest as reserves.
- Before the game the player declares, for each independent character, whether it waits alone (its own unit) or attached to a unit (the two then count as one unit in reserve).
- The enemy deploys normally.
- At the start of the Daemon player's first turn he splits the army into two groups holding as near as possible the same number of units, and names the group he would like to arrive first.
- He then rolls a D6: on 3-6 the group he named makes the Daemonic Assault; on 1-2 the other group does.
- Every unit of the chosen group arrives on that first turn using the Deep Strike rules.
- The other group stays in reserve and is rolled for in the normal way; each unit that becomes available also arrives by Deep Strike.
- A friendly unit Deep Striking within 6" of a Chaos Icon that was already on the table at the start of the turn does not scatter (p. 73).

**Daemonic Rivalry** (p. 27). An independent character of this list may not join a unit of Daemons that belongs to a different Chaos God, and may never join Furies of Chaos.
- Each unit here carries `chaos_god` so a program can check this. Furies, Soul Grinders and unmarked Daemon Princes are `undivided`.
- The book does not say whether two independent characters of different gods may join each other; the rule as written only covers joining units.

**Daemonic Gifts** (p. 27). Daemons carry no wargear. Instead each has Daemonic Gifts - some built into its points cost, others bought as options in its army list entry. Gifts stand in for weapons and wargear and are not psychic powers.
- Gift rules are on pp. 73-75 (wargear.yaml; ranged profiles in weapons.yaml). Prices differ from entry to entry: the full price table is in armoury.yaml.
- Because gifts are not psychic powers, no Psychic test is taken and psychic defences do not stop them (p. 73).

**Daemonic Heralds** (p. 80). Heralds rank below Greater Daemons, so one HQ choice buys up to two models from the Heralds pages. Unique Heralds may be among them, but never two of the same Unique model.
- The Heralds pages hold the four Heralds plus The Masque, Epidemius, The Blue Scribes and Skulltaker.

**Marks of Chaos** (p. 76). A Daemon Prince may be given the Mark of one of the four gods. The Mark changes one value of its profile and opens that god's list of gifts in its army list entry.
- Only one Mark per Daemon Prince; points are from the army list (p. 87).
- A marked Daemon Prince belongs to that god for Daemonic Rivalry.

## HQ

### Keeper of Secrets (p. 79)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Keeper of Secrets | 200 | 8 | 4 | 6 | 6 | 4 | 10 | 6 | 10 | 4+ |

Equipment: aura of acquiescence.

Options:
- Whole squad: May have any of the following

- Not an independent character; the entry lists none of the Greater Daemons as one.

### Great Unclean One (p. 79)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Great Unclean One | 160 | 6 | 4 | 6 | 6 | 5 | 2 | 4 | 10 | 4+ |

Equipment: noxious touch.

Options:
- Whole squad: May have any of the following

### Bloodthirster (p. 79)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Bloodthirster | 250 | 10 | 4 | 7 | 6 | 4 | 5 | 5 | 10 | 4+ |

Equipment: iron hide, daemonic flight.

Options:
- Whole squad: May have any of the following

### Lord of Change (p. 79)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Lord of Change | 250 | 5 | 5 | 6 | 6 | 4 | 5 | 3 | 10 | 3+ |

Equipment: soul devourer, daemonic gaze, bolt of tzeentch, daemonic flight.

Options:
- Whole squad: May have any of the following

- Without Master of Sorcery it fires one ranged gift a turn, like any model; the gift adds a second.
- The sample army on p. 56 prices it at 240 points; the army list's 250 is used.

### Herald of Khorne (p. 81)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Herald of Khorne | 70 | 6 | 3 | 4 | 4 | 2 | 5 | 3 | 10 | 5+ |

Equipment: hellblade.

Options:
- Whole squad: May have one of the following
- Whole squad: May have three of the following

- An independent character, unless he rides a Chariot of Khorne (the chariot removes the rule).
- A steed already gives Iron Hide, so buying Iron Hide as well gains nothing.
- 'May have three of the following' is read as up to three different gifts.

### Herald of Tzeentch (p. 81)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Herald of Tzeentch | 50 | 2 | 4 | 3 | 3 | 2 | 4 | 2 | 10 | 4+ |

Equipment: daemonic gaze.

Options:
- Whole squad: May have one of the following
- Whole squad: May have three of the following

- An independent character, unless he rides a Chariot of Tzeentch (which swaps that rule for Furious Charge).
- Heralds have Daemonic Gaze where Pink Horrors have Warpfire (p. 35).

### Herald of Nurgle (p. 81)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Herald of Nurgle | 50 | 4 | 3 | 4 | 5 | 2 | 3 | 2 | 10 | 5+ |

Equipment: plaguesword.

Options:
- Whole squad: May ride a Palanquin of Nurgle (+15 pts)
- Whole squad: May have three of the following

- An independent character, with or without the palanquin.
- Noxious Touch (poisoned 2+) on a model with a Plaguesword (poisoned 4+) - the book does not say which applies; the better one is the natural reading.

### Herald of Slaanesh (p. 81)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Herald of Slaanesh | 50 | 5 | 3 | 3 | 3 | 2 | 7 | 4 | 10 | 5+ |

Equipment: rending claws, aura of acquiescence.

Options:
- Whole squad: May have one of the following
- Whole squad: May have three of the following

- An independent character, unless she rides a Chariot of Slaanesh (which swaps that rule for Furious Charge).
- The Chariot of Slaanesh gives a 4+ armour save on top of the 5+ invulnerable save.

### Ku'gath (p. 78)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ku'gath | 300 | 6 | 4 | 6 | 6 | 6 | 2 | 5 | 10 | 4+ |

Equipment: cloud of flies, noxious touch, breath of chaos, aura of decay, necrotic missiles.

**Necrotic Missiles.** Ku'gath may throw Nurglings as a ranged weapon: 24" range, AP 2, Ordnance 1, Large Blast. It has no Strength; it is poisoned and wounds on 4+.
- Printed Strength is 'n/a', so the book gives no way to roll armour penetration with it; against vehicles it is best treated as having no effect.

**Nurgling Infestation.** At the start of each of the player's turns in which Ku'gath is on the table - but not the turn he arrives from reserve - the player may roll a D6. On 4+ a new unit of one Nurgling base enters play by Deep Strike within 12" of Ku'gath.
- The book prints "at the beginning of any turn"; it is read as the owning player's turns.
- The new base is free; see `nurgling-infestation-base` in units-summoned.yaml.

- Not an independent character.
- He has several ranged gifts (Breath of Chaos, Aura of Decay, Necrotic Missiles) but no Master of Sorcery, so he uses one a turn.

### Fateweaver (p. 78)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Fateweaver | 333 | 4 | 5 | 5 | 5 | 3 | 4 | 2 | 9 | 3+ |

Equipment: soul devourer, daemonic flight, master of sorcery, we are legion, breath of chaos, daemonic gaze, boon of mutation, bolt of tzeentch.

**Oracle of Eternity.** Fateweaver and every friendly unit within 6" may re-roll all failed armour, invulnerable and cover saves. But each time Fateweaver suffers an unsaved wound he must take a Leadership test; if he fails he is removed as a casualty.
- His Leadership is 9, the only profile in the book below 10.

- Not an independent character.
- Master of Sorcery lets him fire two different ranged gifts a turn; We are Legion lets them go at different targets.

### Skarbrand (p. 78)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Skarbrand | 300 | 10 | 0 | 8 | 6 | 4 | 5 | 6 | 10 | 4+ |

Equipment: iron hide, breath of chaos, instrument of chaos.

**Rage Embodied.** Skarbrand and every unit within 24" of him, friend or enemy, must re-roll failed to-hit rolls in close combat.

**Bellow of Endless Fury.** Skarbrand has the Breath of Chaos and Instrument of Chaos gifts in addition to the Iron Hide listed in his entry.

- Not an independent character. No Daemonic Flight, unlike a Bloodthirster.
- BS 0, but Breath of Chaos is a template and needs no roll to hit.

### The Masque (p. 80)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| The Masque | 100 | 5 | 4 | 3 | 3 | 2 | 7 | 4 | 10 | 3+ |

Equipment: aura of acquiescence, soporific musk, rending claws, instrument of chaos, pavane of slaanesh, we are legion.

**The Eternal Dance.** The Masque may use her Pavane of Slaanesh three times in each of her Shooting phases.
- With We are Legion each use may be aimed at a different unit; a unit can still only be moved by a Pavane once per turn.

- Hit & Run comes from Soporific Musk.

### Epidemius (p. 80)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Epidemius | 110 | 4 | 3 | 4 | 5 | 3 | 3 | 3 | 10 | 5+ |

Equipment: cloud of flies, plaguesword, aura of decay.

**The Tally of Pestilence.** While Epidemius is on the table, count every model killed anywhere on the table by a follower of Nurgle. At the start of each of the player's turns the running total sets bonuses that apply, from then on and while Epidemius remains on the table, to every follower of Nurgle on either side.
- A follower of Nurgle is any Daemon of Nurgle or any model with the Mark of Nurgle - friendly or enemy, for both the counting and the bonuses.
- The bonuses are cumulative.

- An independent character.
- His profile equals a Herald of Nurgle on a Palanquin; the palanquin is part of the model, not an option.

### The Blue Scribes (p. 80)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| The Blue Scribes | 130 | 2 | 4 | 3 | 3 | 2 | 4 | 3 | 10 | 4+ |

Equipment: master of sorcery, we are legion, warpfire, bolt of tzeentch, boon of mutation, daemonic gaze, breath of chaos, pavane of slaanesh, aura of decay.

**Watch this!.** In their Shooting phase, before making their second ranged attack, roll a D6. On 4-6 they carry on as normal; on 1-3 they must use again the same power they have just used.
- The second attack comes from Master of Sorcery; on a 1-3 this overrides that gift's 'not the same one twice' limit.

- An independent character; a single model (two Blue Horrors on a Disc) that moves as jump infantry.
- Carries gifts of Slaanesh and Nurgle as well as Tzeentch, but belongs to Tzeentch for Daemonic Rivalry.

### Skulltaker (p. 80)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Skulltaker | 140 | 7 | 3 | 4 | 4 | 2 | 5 | 4 | 10 | 5+ |
| Skulltaker on Juggernaut | 175 | 7 | 3 | 5 | 5 | 3 | 5 | 5 | 10 | 5+ |
| Skulltaker on Chariot | 160 | 7 | 3 | 5 | 5 | 4 | 5 | 5 | 10 | 5+ |

Equipment: hellblade, iron hide, fury of khorne, blessing of the blood god.

Options:
- Whole squad: May have one of the following

**Skulls for the Skull Throne!.** Against models that are not vehicles, Skulltaker's close combat attacks are Rending on rolls of 4+ instead of 6, and every Rending wound he causes also inflicts Instant Death.

- An independent character, unless he rides a Chariot of Khorne (the chariot removes the rule, p. 76).
- His chariot costs +20 where a Herald of Khorne pays +15; both as printed.
- He already has Iron Hide, so the steed's Iron Hide adds nothing.
- His Hellblade is a power weapon, so his attacks ignore armour saves even when they do not rend.

## Elites

### Fiends of Slaanesh (p. 82)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Fiend | 30 | 4 | 0 | 5 | 4 | 2 | 5 | 5 | 10 | 5+ |

Equipment: soporific musk, rending claws.

Options:
- Up to 1 model: add unholy might (+10 pts)

- Hit & Run comes from the Soporific Musk gift.

### Flamers of Tzeentch (p. 82)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Flamer | 35 | 2 | 4 | 4 | 4 | 1 | 3 | 2 | 10 | 4+ |

Equipment: warpfire, breath of chaos.

Options:
- Up to 1 model: add bolt of tzeentch (+30 pts)

- Each Flamer has two ranged gifts (Warpfire and Breath of Chaos) but, without Master of Sorcery, fires one of them a turn.

### Bloodcrushers of Khorne (p. 83)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Bloodcrusher | 40 | 5 | 0 | 5 | 5 | 2 | 4 | 3 | 10 | 5+ |

Equipment: hellblade, iron hide.

Options:
- Up to 1 model: add fury of khorne (+10 pts)
- Up to 1 model: add chaos icon (+25 pts)
- Up to 1 model: add instrument of chaos (+5 pts)

- Bloodletters riding Juggernauts; the profile already includes the mount.

### Beasts of Nurgle (p. 83)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Beast | 35 | 3 | 0 | 4 | 5 | 2 | 2 | D6 | 10 | 5+ |

Options:
- Up to 1 model: add noxious touch (+10 pts)

**Random Poisoned Attacks.** Each Beast has D6 Attacks in close combat, rolled afresh every time it is about to attack. Those attacks are poisoned and wound on 4+.
- A Beast given Noxious Touch wounds on 2+ instead.
- The Chaos Spawn created by Boon of Mutation uses the 'Random Attacks' part of this rule (p. 73).

- No Daemonic Gifts are included; the unit page lists none.
- Unit type is Infantry as printed, despite the name.

## Troops

### The Changeling (p. 85)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Changeling | 5+ | 2 | 3 | 3 | 3 | 1 | 3 | 1 | 10 | 4+ |

Equipment: warpfire.

**Glamour of Tzeentch.** Used in the enemy Shooting phase. The Changeling picks an enemy unit he can see that is about to fire; if it is within 24" of him, that unit must either hold its fire or take a Leadership test to shoot.
- A unit that holds its fire does nothing in that Shooting phase.
- If it chooses to fire it takes a Leadership test (vehicles too, counting as Ld 10). Passed - it shoots normally.
- Failed - it must at once fire all its weapons at one of its own side's units, chosen by the Changeling from the enemy units he can see.
- If he can see no second enemy unit, the unit that failed simply stands confused and does not fire.
- The text reads as one use per enemy Shooting phase ("pick any enemy unit"), but no limit is stated.

- Always fielded in a unit of Pink Horrors taken as a normal Troops choice; he is an upgrade to one of its models, once per army (+5 points).
- Not an independent character; his profile is a Pink Horror's.

### Bloodletters of Khorne (p. 84)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Bloodletter | 16 | 5 | 0 | 4 | 4 | 1 | 4 | 2 | 10 | 5+ |

Equipment: hellblade.

Options:
- Up to 1 model: add fury of khorne (+10 pts)
- Up to 1 model: add chaos icon (+25 pts)
- Up to 1 model: add instrument of chaos (+5 pts)

### Daemonettes of Slaanesh (p. 84)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Daemonette | 14 | 4 | 0 | 3 | 3 | 1 | 6 | 3 | 10 | 5+ |

Equipment: rending claws, aura of acquiescence.

Options:
- Up to 1 model: add transfixing gaze (+5 pts)
- Up to 1 model: add chaos icon (+25 pts)
- Up to 1 model: add instrument of chaos (+5 pts)

### Plaguebearers of Nurgle (p. 84)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Plaguebearer | 15 | 3 | 0 | 4 | 5 | 1 | 2 | 1 | 10 | 5+ |

Equipment: plaguesword.

Options:
- Up to 1 model: add noxious touch (+10 pts)
- Up to 1 model: add chaos icon (+25 pts)
- Up to 1 model: add instrument of chaos (+5 pts)

- The three options total 40 points; the sample army on p. 56 says 35 for "all options".

### Pink Horrors of Tzeentch (p. 85)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Pink Horror | 17 | 2 | 3 | 3 | 3 | 1 | 3 | 1 | 10 | 4+ |

Equipment: warpfire.

Options:
- Up to 1 model: add bolt of tzeentch (+10 pts)
- Up to 1 model: add chaos icon (+25 pts)
- Up to 1 model: add instrument of chaos (+5 pts)
- Up to 1 model: Upgrade another model (once per army) to The Changeling

- Blue Horrors (p. 35): splitting is not in the rules. Two Blue Horror models on one 25mm round base may be mixed into the unit and count exactly as one Pink Horror.
- The book does not say whether the model with Bolt of Tzeentch keeps its Warpfire; nothing says it is replaced, but a model fires one weapon a turn.
- The sample army on p. 56 charges 25 points for the Bolt of Tzeentch; the army list's +10 is used.

### Nurglings (p. 85)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Nurglings | 13 | 2 | 0 | 3 | 3 | 3 | 2 | 3 | 10 | 5+ |

- Priced and counted per base (13 points per base, 3-9 bases).
- No Daemonic Gifts and no options.
- Ku'gath's Nurgling Infestation creates extra single-base units of these (p. 48).

## Fast Attack

### Flesh Hounds of Khorne (p. 86)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Flesh Hound | 15 | 4 | 0 | 4 | 4 | 1 | 4 | 2 | 10 | 5+ |

Equipment: blessing of the blood god.

Options:
- Up to 1 model: add fury of khorne (+10 pts)
- Up to 1 model: Upgrade another model (once per army) to Karanak

- Printed under Fast Attack in the army list. Karanak's page (55) calls the unit 'a normal Elites choice'; the army list is followed.
- Blessing of the Blood God gives the pack a 2+ invulnerable save against wounds from psychic powers and force weapons.

### Seekers of Slaanesh (p. 86)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Seeker | 17 | 4 | 0 | 3 | 3 | 1 | 6 | 4 | 10 | 5+ |

Equipment: rending claws, aura of acquiescence.

Options:
- Up to 1 model: add transfixing gaze (+5 pts)
- Up to 1 model: add chaos icon (+25 pts)
- Up to 1 model: add instrument of chaos (+5 pts)

- Daemonettes riding Mounts of Slaanesh. Fleet is NOT printed for Seekers (Daemonettes have it); as cavalry the rulebook lets them use Fleet anyway.

### Screamers of Tzeentch (p. 86)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Screamers | 16 | 3 | 0 | 4 | 4 | 1 | 3 | 1 | 10 | 4+ |

Options:
- Up to 1 model: add unholy might (+5 pts)

**Warp Jaws.** Screamers count as carrying melta bombs.

- No Daemonic Gifts are included. The profile is the printed one; no Toughness bonus for being jetbikes is mentioned.

### Furies of Chaos (p. 86)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Fury | 15 | 3 | 0 | 4 | 4 | 1 | 3 | 2 | 10 | 5+ |

- No independent character may ever join Furies (Daemonic Rivalry, p. 27).
- No gifts and no options.

### Karanak (p. 86)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Karanak | 35+ | 5 | 0 | 5 | 4 | 1 | 4 | 3 | 10 | 5+ |

Equipment: fury of khorne, blessing of the blood god, instrument of chaos.

**Prey of the Blood God.** While Karanak is alive, his whole unit has the Move Through Cover rule.

- Always fielded in a unit of Flesh Hounds; he is an upgrade to one of its models, once per army (+35 points).
- His page calls Flesh Hounds 'a normal Elites choice'; the army list prints them, and him, under Fast Attack. The army list is followed.
- Not an independent character.
- Whether the +35 is added to the Hound's 15 points or replaces it is not spelled out; 'upgrade ... +35 pts' is read as added.

## Heavy Support

### Soul Grinder of Chaos (p. 87)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 135 | 13 | 13 | 11 | 3 | 3 | 6 | 3 | 4 | walker |

Equipment: dreadnought close combat weapon, dreadnought close combat weapon, harvester, mawcannon.

Options:
- Whole squad: Upgrade the Mawcannon to be able to use any of the following profiles

**Daemon (Soul Grinder).** For a Soul Grinder the Daemon rule means only that it deploys like every other Daemon (Daemonic Assault, arriving by Deep Strike) and that it ignores 'Shaken' and 'Stunned' damage results.
- It has no Save, so the invulnerable save and Eternal Warrior parts of the rule do nothing for it.

- Two Dreadnought close combat weapons (the extra Attack is in the profile); the Harvester is built into one of them.
- The Mawcannon has only the Vomit profile unless Phlegm and/or Tongue are bought; both may be bought.
- With more than one profile the player declares which one before firing. One 'weapon destroyed' result on the cannon removes all its profiles.
- The 4th edition 'Crew Shaken' and 'Crew Stunned' results are the ones ignored.
- The entry does not print a Strength for the close combat weapons beyond S 6 on the profile; the rulebook's Dreadnought close combat weapon rules apply.

### Daemon Prince of Chaos (p. 87)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Daemon Prince | 80 | 7 | 5 | 5 | 5 | 4 | 5 | 4 | 10 | 5+ |

Options:
- Whole squad: May have any of the following
- Whole squad: May have one of the following
- Whole squad: Models with the Mark of Tzeentch may have any of the following. requires option mark, choice mark-of-tzeentch
- Whole squad: Models with the Mark of Khorne may have any of the following. requires option mark, choice mark-of-khorne
- Whole squad: Models with the Mark of Slaanesh may have any of the following. requires option mark, choice mark-of-slaanesh
- Whole squad: Models with the Mark of Nurgle may have any of the following. requires option mark, choice mark-of-nurgle
- Whole squad: Models that do not have the Mark of Khorne may also have one of the following (models with the Mark of Tzeentch may have up to two)

- A Heavy Support choice in this list, not HQ, and not an independent character.
- No Daemonic Gifts are included in the 80 points.
- An unmarked Daemon Prince may still take one of the three ranged gifts; only the Mark of Khorne bars them.
- A Khorne-marked Prince may still buy Death Strike (a ranged weapon) from the Khorne list.

## Armoury

**Daemonic steeds:** Juggernaut of Khorne ?; Chariot of Khorne ?; Disc of Tzeentch ?; Chariot of Tzeentch ?; Palanquin of Nurgle ?; Mount of Slaanesh ?; Chariot of Slaanesh ?.

**Marks of chaos:** Mark of Khorne 15; Mark of Slaanesh 10; Mark of Nurgle 30; Mark of Tzeentch 25.

**Soul grinder upgrades:** Mawcannon: Phlegm profile 25; Mawcannon: Tongue profile 25.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Daemonic Gaze | 24" | 5 | 3 | Assault 3 |
| Death Strike | 12" | 7 | 2 | Assault 1 |
| Bolt of Tzeentch | 24" | 8 | 1 | Assault 1 |
| Warpfire | 18" | 4 | 4 | Assault 3 |
| Breath of Chaos | Template | n/a | n/a | None, Template |
| Boon of Mutation | 6" | n/a | n/a | None |
| Pavane of Slaanesh | 18" | n/a | n/a | None |
| Aura of Decay | 6" | 2 | - | None |
| Necrotic Missiles | 24" | n/a | 2 | Ordnance 1, Ordnance, Large blast |
| Mawcannon (Vomit) | Template | 6 | 4 | Assault 1, Template |
| Mawcannon (Tongue) | 24" | 10 | 1 | Assault 1 |
| Mawcannon (Phlegm) | 36" | 8 | 3 | Assault 1, Large blast |
| Harvester | 24" | 4 | 5 | Assault 6 |

## Wargear

- **Boon of Mutation** (p. 73): A ranged attack against one enemy model, needing no line of sight and usable even when the Daemon or its target is locked in combat. Roll to hit; if it hits and the target proves to be within 6", the target takes a Toughness test and is removed as a casualty if it fails.
- **Breath of Chaos** (p. 73): A template weapon with no Strength. Every model wholly or partly under the template takes a wound on a D6 roll of 4+, with no armour or cover save allowed.
- **Chaos Icon** (p. 73): A friendly unit that Deep Strikes within 6" of the icon does not roll for scatter.
- **Iron Hide** (p. 73): The model has a 3+ armour save, in addition to the invulnerable save on its profile.
- **Daemonic Flight** (p. 73): The model moves as jump infantry.
- **Daemonic Gaze** (p. 73): A ranged weapon: 24", Strength 5, AP 3, Assault 3.
- **Unholy Might** (p. 73): +1 Strength on the model's profile.
- **Instrument of Chaos** (p. 73): If a close combat involving the bearer ends in a draw, the bearer's side counts as having won it by one wound. If both sides have an Instrument the result stays a draw.
- **Blessing of the Blood God** (p. 74): A 2+ invulnerable save against wounds caused by psychic powers or by force weapons.
- **Death Strike** (p. 74): A whip, flaming skull or similar ranged weapon: 12", Strength 7, AP 2, Assault 1.
- **Fury of Khorne** (p. 74): The model's close combat attacks are Rending.
- **Hellblade** (p. 74): A power weapon, as in the rulebook.
- **Bolt of Tzeentch** (p. 74): A ranged weapon: 24", Strength 8, AP 1, Assault 1.
- **Master of Sorcery** (p. 74): The model may fire one more ranged weapon than normal in each of its Shooting phases, but still never the same one twice.
- **Soul Devourer** (p. 74): The Daemon counts as armed with a power weapon. A model that suffers unsaved wounds from its close combat attacks must at once take a Leadership test for each such wound, on its own Leadership; if it fails any of them it suffers Instant Death.
- **Warpfire** (p. 74): A ranged weapon: 18", Strength 4, AP 4, Assault 3.
- **We are Legion** (p. 74): In the Shooting phase the Daemon may fire each of its ranged weapons at a different target, declaring all the targets before rolling to hit. It may then assault any one of the enemies it fired at.
- **Aura of Acquiescence** (p. 75): The model counts as having both assault grenades and defensive grenades, but gets no Strength bonus from them against vehicles in close combat.
- **Pavane of Slaanesh** (p. 75): A ranged attack with an 18" range that does no damage. Roll to hit as normal; if the target unit is hit, the firer at once moves that unit up to D6".
- **Rending Claws** (p. 75): A pair of rending close combat weapons. The extra Attack for the second weapon is already counted in the Daemon's profile.
- **Soporific Musk** (p. 75): The Daemon has the Hit & Run special rule.
- **Transfixing Gaze** (p. 75): The Daemon's player may make one model in base contact with the Daemon lose one Attack in close combat.
- **Aura of Decay** (p. 75): Counts as a ranged weapon, and may be used even while the Daemon or its targets are locked in combat. When used, every enemy model within 6" takes one automatic Strength 2 hit with no AP value; roll to wound as normal.
- **Cloud of Flies** (p. 75): The model counts as having both assault grenades and defensive grenades, but gets no Strength bonus from them against vehicles in close combat. The same effect as Aura of Acquiescence.
- **Noxious Touch** (p. 75): The Daemon's close combat attacks are poisoned and wound on 2+, whatever the target's Toughness.
- **Plaguesword** (p. 75): A poisoned close combat weapon that wounds every opponent on 4+.
- **Juggernaut of Khorne** (p. 76): The rider gains +1 Strength, +1 Toughness, +1 Wound, +1 Attack and the Iron Hide gift (3+ armour save).
- **Chariot of Khorne** (p. 76): The rider gains +1 Strength, +1 Toughness, +2 Wounds, +1 Attack and the Iron Hide gift, and loses the Independent Character rule.
- **Mount of Slaanesh** (p. 76): The Herald gains +1 Attack and becomes Cavalry instead of Infantry.
- **Chariot of Slaanesh** (p. 76): The Herald gains +2 Attacks, +1 Toughness, +3 Wounds and a 4+ armour save, becomes Cavalry instead of Infantry, and swaps the Independent Character rule for Furious Charge.
- **Disc of Tzeentch** (p. 76): The Herald gains +1 Attack and becomes Jump Infantry instead of Infantry.
- **Chariot of Tzeentch** (p. 76): The Herald gains +2 Attacks, +1 Toughness and +3 Wounds, becomes a Jetbike instead of Infantry, and swaps the Independent Character rule for Furious Charge.
- **Palanquin of Nurgle** (p. 76): The Herald gains +1 Attack and +1 Wound. Unit type is unchanged.
- **Mark of Khorne** (p. 76): The Daemon Prince has 5 Attacks instead of 4.
- **Mark of Slaanesh** (p. 76): The Daemon Prince has Initiative 6 instead of 5.
- **Mark of Nurgle** (p. 76): The Daemon Prince has Toughness 6 instead of 5.
- **Mark of Tzeentch** (p. 76): The Daemon Prince has a 4+ invulnerable save instead of 5+.
- **Mawcannon** (p. 45): The Soul Grinder's mouth weapon. Every Soul Grinder can fire the Vomit profile; Tongue and Phlegm are bought as upgrades. With upgrades the player declares which profile is used before firing. One 'weapon destroyed' result destroys every profile. Profiles in weapons.yaml.
- **Harvester** (p. 45): Rapid-firing gun built into one of the Soul Grinder's close combat weapons: 24", Strength 4, AP 5, Assault 6.
- **Dreadnought close combat weapon** (p. 87): The Soul Grinder has two; the extra Attack is already in its profile. The codex gives no rules and relies on the rulebook's.
- **Necrotic Missiles** (p. 48): Ku'gath's thrown Nurglings: a poisoned ranged weapon that wounds on 4+. 24", AP 2, Ordnance 1, Large Blast; no Strength value.

