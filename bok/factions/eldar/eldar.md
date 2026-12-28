# Eldar: Codex Eldar 3rd ed.

A period army list for play under the 4th edition rules. Source: codex-eldar. Strategy Rating 3. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Fleet of Foot** (p. 4). As the Fleet universal special rule - a unit that does not shoot may instead run D6" in the Shooting phase, ignoring difficult terrain - but the codex bars a list of models from running.
- May not run: the Avatar; vehicles and jetbikes; Dark Reapers; any unit that includes an anti-grav platform or a support weapon.
- May not run: any model with a save better than 4+. The Exarchs of Dire Avengers, Howling Banshees and Fire Dragons are exempt from this.
- Phoenix Lords may run despite their 3+ save (p. 42).
- A squad whose Exarch may not run (for example Swooping Hawks with a 3+ save Exarch) is held back by coherency.

**Exarch warrior powers** (p. 38). An Exarch may buy up to two warrior powers, chosen from the two listed in his squad's entry. Each power's rule is recorded with the unit that can take it.
- Per the Q&A, powers that affect close combat attacks are treated as special weapons.
- Phoenix Lords come with three fixed powers each.

**Eldar wargear and the rulebook** (p. 34). Where a codex wargear entry differs from the rulebook, the codex entry is used; anything the codex does not describe works as the rulebook says.

**Special characters** (p. 39-43). Eldrad Ulthran, Iyanna Arienal, Nuadhu 'Fireheart' and the Phoenix Lords may only be fielded when both players agree to special characters, exactly as written and with no extra equipment. See characters.yaml.

## HQ

### Avatar of the Bloody-Handed God (Codex Eldar 3rd ed.) (0-1) (p. 8)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Avatar | 80 | 10 | 0 | 6 | 6 | 4 | 5 | 3 | 10 | 5+ |

Equipment: wailing doom.

**Inspiring.** Every Eldar unit with a model within 12" of the Avatar automatically passes any Morale check it has to take while fighting in an assault. While the Avatar itself is in close combat, those units also add +1 to their combat result, as if they had caused one more wound.

**Invulnerable.** The Avatar's 5+ save is an invulnerable save, usable against every wound.

**Daemon.** The Avatar counts as a Daemon for any weapon or ability with special rules against Daemons.

- An independent character. It may not use Fleet of Foot and may not ride in a Wave Serpent or Falcon.
- The codex's Monstrous Creature rule (2D6 armour penetration, no armour saves against its close combat attacks) matches the rulebook unit type.
- Its weapon, the Wailing Doom, is described on printed p. 36, which is missing from the scan (unclear).

### Farseer (Codex Eldar 3rd ed.) (p. 8)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Farseer | 40 | 5 | 5 | 3 | 4 | 3 | 5 | 1 | 10 | 4+ |

Equipment: rune armour.

Options:
- Whole squad: may take items from the Armoury
- Must buy between 1 and 4 Farseer psychic powers at the armoury costs: Eldritch Storm 35, Fortune 20, Guide 30, Mind War 15.
- may lead a warlock bodyguard

Transport: wave serpent (squad of 10 or fewer).

**Farseer and bodyguard.** A Farseer on his own is an independent character. While one or more Warlocks accompany him he is not; he and they form a single unit.

- On a jetbike (armoury, 30 points) he becomes a jetbike model, may not use Fleet of Foot, and every Warlock in his unit must also be on a jetbike.
- The Wave Serpent (+110 points) carries the Farseer and his Warlocks.

### Warlock Bodyguard (Codex Eldar 3rd ed.) (p. 9)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warlock | 11 | 4 | 4 | 3 | 3 | 1 | 4 | 1 | 8 | 4+ |
| Jetbike Warlock | 25 | 4 | 4 | 3 | 3(4) | 1 | 4 | 1 | 8 | 3+ |

Bought with a Farseer, up to 5 Warlocks per Farseer; not a separate HQ choice (confirmed by the Q&A).

Squad: Up to 5 Warlocks for each Farseer in the army.

Equipment: rune armour.

Options:
- Any model: Each Warlock may take up to two weapons from the armoury
- Any model: Each Warlock may buy one Warlock power at the armoury cost: Conceal 20, Destructor 15, Embolden 10, Enhance 15.
- Any model: becomes Jetbike Warlock with eldar jetbike (+25 pts per model)

**Warlocks.** Warlocks are characters but never act alone. Each one either stays in the Farseer's unit or is assigned to a Wraithguard squad, Guardian squad, Guardian Jetbike Squadron or Support Weapon Battery, as those entries allow.
- Only the Farseer's own unit may hold more than one Warlock; any other unit takes one at most.
- Per the Q&A, an assigned Warlock is simply part of that unit (he counts for its size and strength, and is no longer an HQ model).
- Every Warlock, wherever he serves, counts against his Farseer's allowance of five.

- A jetbike Warlock costs 11 + 25 = 36 points. The Guardian Jetbike Squadron entry prints 41; the Q&A confirms 36.
- The armoury restricts its Wargear list to Farseers, yet the Q&A lets a Warlock take runes of witnessing; treat that as a ruling for Codex Craftworld Eldar lists.
- Jetbike Warlocks may not use Fleet of Foot.

## Elites

### Warp Spiders (Codex Eldar 3rd ed.) (p. 9)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warp Spider | 22 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 9 | 3+ |
| Exarch | 12 | 5 | 5 | 3 | 3 | 1 | 6 | 2 | 9 | 3+ |

Squad: 5-10 Warp Spiders.

Equipment: death spinner, warp jump generator.

Options:
- Up to 1 model: becomes Exarch (+12 pts)
- Exarch: replace death spinner with exarch death spinner (+10 pts). requires option exarch; A second death spinner; the pair fires as one Assault 2 weapon instead of Rapid Fire
- Exarch: add powerblades (+15 pts). requires option exarch
- Exarch: one of: surprise assault +30; withdraw +15. requires option exarch

**Surprise Assault.** When the Exarch and his squad charge, they gain +2 Attacks for charging instead of +1.

**Withdraw.** If the squad is still in close combat at the end of the Assault phase, it may choose to fall back out of the fight. The enemy may only consolidate 3", and the squad regroups automatically once the move is made.
- The move otherwise follows the normal fall back rules.
- Per the Q&A it can only be used when neither side is already falling back from that combat.

- Too heavily armoured (3+) to use Fleet of Foot. No Wave Serpent option.

### Striking Scorpions (Codex Eldar 3rd ed.) (p. 10)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Scorpion | 16 | 4 | 4 | 4 | 3 | 1 | 5 | 1 | 9 | 3+ |
| Exarch | 12 | 5 | 5 | 4 | 3 | 1 | 6 | 2 | 9 | 3+ |

Squad: 5-10 Striking Scorpions.

Equipment: shuriken pistol, chainsword, mandiblaster.

Options:
- Whole squad: add plasma grenades, haywire grenades (+3 pts per model)
- Up to 1 model: becomes Exarch (+12 pts)
- Exarch: one of: biting blade +5; scorpions claw +15. requires option exarch
- Exarch: one of: crushing blow +10; stealth +20. requires option exarch

Transport: wave serpent (squad of 10 or fewer).

**Crushing Blow.** The Exarch makes all his close combat attacks at +1 Strength.

**Stealth.** A squad led by this Exarch may infiltrate when the mission allows it.

- Too heavily armoured (3+) to use Fleet of Foot.
- The summary's generic Exarch line shows Strength 3; the Scorpion Exarch is Strength 4 as printed in this entry.

### Howling Banshees (Codex Eldar 3rd ed.) (p. 10)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Banshee | 16 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 9 | 4+ |
| Exarch | 16 | 5 | 5 | 3 | 3 | 1 | 6 | 2 | 9 | 3+ |

Squad: 5-10 Howling Banshees.

Equipment: shuriken pistol, power weapon, banshee mask.

Options:
- Up to 1 model: becomes Exarch (+16 pts)
- Exarch: one of: executioner +5; powerblades +5. requires option exarch
- Exarch: one of: war shout +20; acrobatic +8. requires option exarch

Transport: wave serpent (squad of 10 or fewer).

**War Shout.** When the Exarch uses her Banshee mask, the enemy unit she is fighting must pass a Leadership test or fight at -1 Weapon Skill for the rest of that Assault phase.

**Acrobatic.** Before she makes her close combat attacks, the Exarch may be moved into contact with any model in the enemy unit that her player chooses.

- The Exarch keeps Fleet of Foot despite her 3+ save.
- The Exarch takes the Executioner in place of her power weapon, or adds powerblades; the entry offers one or the other.

### Fire Dragons (Codex Eldar 3rd ed.) (p. 10)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Fire Dragon | 17 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 9 | 4+ |
| Exarch | 11 | 5 | 5 | 3 | 3 | 1 | 6 | 2 | 9 | 3+ |

Squad: 5-10 Fire Dragons.

Equipment: fusion gun, melta bombs.

Options:
- Whole squad: add plasma grenades (+2 pts per model)
- Up to 1 model: becomes Exarch (+11 pts)
- Exarch: replace fusion gun with firepike (+18 pts). requires option exarch
- Exarch: one of: burning fist +20; tank hunter +15. requires option exarch

Transport: wave serpent (squad of 10 or fewer).

**Burning Fist.** In close combat the Exarch may re-roll his to-wound rolls, and his attacks ignore armour saves.

**Tank Hunter.** The Exarch may re-roll his armour penetration rolls, shooting or in close combat, against anything with an Armour Value.

- The Exarch keeps Fleet of Foot despite his 3+ save.

### Wraithguard (Codex Eldar 3rd ed.) (p. 11)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wraithguard | 35 | 4 | 4 | 5 | 5 | 1 | 4 | 1 | 10 | 3+ |

Squad: 5-10 Wraithguard.

Equipment: wraithcannon.

Options:
- Up to 1 model: May be joined by one Warlock from a Farseer's bodyguard (+11 pts). requires army has farseer

Transport: wave serpent (squad of 5 or fewer).

**Wraithsight.** At the start of each Eldar turn, roll a D6 for every Wraithguard unit that is not led by a Farseer or Warlock. On a 1 the unit does nothing at all that turn.

- A character who joins the unit becomes Fearless too.
- Too heavily armoured (3+) to use Fleet of Foot. May not ride in a Falcon.
- The wraithcannon's special rules are on the missing p. 36 (unclear); only its summary profile is recorded.
- The Warlock's weapons and power are bought from the armoury as in the Warlock Bodyguard entry.

## Troops

### Rangers (Codex Eldar 3rd ed.) (p. 11)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ranger | 19 | 3 | 4 | 3 | 3 | 1 | 4 | 1 | 8 | 5+ |

Squad: 3-10 Rangers.

Equipment: ranger long rifle, shuriken pistol, cameleoline cloak.

**Cameleoline Cloaks.** The squad adds +1 to any cover save it is entitled to, and has a 6+ cover save even when it is in the open.

- The codex's 'Infiltrators' and 'Difficult Terrain' rules are the universal rules Infiltrate and Move Through Cover.
- No Exarch, no options and no Wave Serpent.

### Guardian Storm Squad (Codex Eldar 3rd ed.) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardian | 8 | 3 | 3 | 3 | 3 | 1 | 4 | 1 | 8 | 5+ |
| Warlock | 11 | 4 | 4 | 3 | 3 | 1 | 4 | 1 | 8 | 4+ |

Squad: 5-20 Guardians.

Equipment: shuriken pistol, close combat weapon.

Options:
- Whole squad: add plasma grenades, krak grenades (+2 pts per model)
- Whole squad: add haywire grenades (+3 pts per model)
- Up to 2 models: one of: fusion gun +4; flamer +3
- Up to 1 model: May be joined by one Warlock from a Farseer's bodyguard (+11 pts). requires army has farseer

Transport: wave serpent (squad of 10 or fewer).

- The Warlock's weapons and power are bought from the armoury as in the Warlock Bodyguard entry.
- Only a squad of 10 models or fewer may take the Wave Serpent (+110 points).

### Dire Avengers (Codex Eldar 3rd ed.) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Dire Avenger | 12 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 9 | 4+ |
| Exarch | 14 | 5 | 5 | 3 | 3 | 1 | 6 | 2 | 9 | 3+ |

Squad: 5-10 Dire Avengers.

Equipment: shuriken catapult.

Options:
- Up to 1 model: becomes Exarch (+14 pts)
- Exarch: one of: shuriken pistol and power weapon +10; shuriken pistol and diresword +20. requires option exarch
- Exarch: one of: distract +8; defend +12. requires option exarch

Transport: wave serpent (squad of 10 or fewer).

**Distract.** In close combat, one enemy model in base contact with the Exarch, picked by the Eldar player, loses 1 Attack. This can leave it with none.

**Defend.** In close combat the Exarch may choose to fight defensively. He then strikes last, but enemy models hit him only on a 6.

- The Exarch keeps Fleet of Foot despite his 3+ save.

### Guardian Defender Squad (Codex Eldar 3rd ed.) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardian | 8 | 3 | 3 | 3 | 3 | 1 | 4 | 1 | 8 | 5+ |
| Warlock | 11 | 4 | 4 | 3 | 3 | 1 | 4 | 1 | 8 | 4+ |

Squad: 5-20 Guardians.

Equipment: shuriken catapult.

Options:
- Whole squad: add plasma grenades (+2 pts per model)
- Up to 1 model: one of: shuriken cannon +35; scatter laser +40; eldar missile launcher +55; bright lance +50; starcannon +50
- Up to 1 model: May be joined by one Warlock from a Farseer's bodyguard (+11 pts). requires army has farseer

Transport: wave serpent (squad of 10 or fewer).

**Heavy weapon platform.** One anti-grav platform with a heavy weapon may join the squad; its price includes two Guardian crew. One crewman fires the platform, and it may move and still fire its heavy weapon; the other crewman shoots his own weapon.
- The two crew do not count towards the squad's minimum or maximum size (Chapter Approved 2003 correction, p. 95, reprinted 2004 p. 111).
- With one crewman dead the platform works as normal. With both dead it is useless.
- The platform itself cannot be hit.
- Per the Q&A, line of sight is needed from both a crewman and the weapon, and range is measured from the weapon.

- A squad with a platform may not use Fleet of Foot and may not ride in a Wave Serpent or Falcon.
- Only a squad of 10 models or fewer may take the Wave Serpent (+110 points).
- Chapter Approved 2003 correction (p. 95, reprinted 2004 p. 111): the platform's two crew do not count towards the 5-20 squad size; the platform prices are unchanged. The codex as printed does not say whether they count.
- The Warlock's weapons and power are bought from the armoury as in the Warlock Bodyguard entry.

## Fast Attack

### Guardian Jetbike Squadron (Codex Eldar 3rd ed.) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Jetbike | 35 | 3 | 3 | 3 | 3(4) | 1 | 4 | 1 | 8 | 3+ |
| Jetbike Warlock | 36 | 4 | 4 | 3 | 3(4) | 1 | 4 | 1 | 8 | 3+ |

Squad: 3-10 Guardian jetbikes.

Equipment: twin linked shuriken catapults, shuriken pistol.

Options:
- Up to 3 models (1 jetbike in every 3): replace twin linked shuriken catapults with shuriken cannon (+20 pts per model)
- Up to 1 model: May be joined by one Warlock from a Farseer's bodyguard, mounted on a jetbike (+36 pts). requires army has farseer

- The twin-linked shuriken catapults are on the bike; the rider carries the shuriken pistol.
- Jetbikes may not use Fleet of Foot. Eldar jetbikes may always move 6" in the Assault phase (see eldar-jetbike in wargear.yaml).
- This entry prints the Jetbike Warlock at 41 points; the Q&A rules that 36 (11 + 25 for the jetbike) is correct.
- Chapter Approved 2003 correction (p. 95, reprinted 2004 p. 111) reprints the profile table with the Jetbike Warlock at 36 points; the other values are unchanged. The codex as printed has 41.
- The Warlock's weapons and power are bought from the armoury as in the Warlock Bodyguard entry.

### Shining Spears (Codex Eldar 3rd ed.) (p. 13)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Shining Spear | 50 | 4 | 4 | 3 | 3(4) | 1 | 5 | 1 | 9 | 3+ |
| Exarch | 20 | 5 | 5 | 3 | 3(4) | 1 | 6 | 2 | 9 | 3+ |

Squad: 3-5 Shining Spears.

Equipment: twin linked shuriken catapults, laser lance.

Options:
- Up to 1 model: becomes Exarch (+20 pts)
- Exarch: one of: bright lance +25; power weapon +5. requires option exarch
- Exarch: one of: skilful rider +5; evade +10. requires option exarch

**Skilful Rider.** The Exarch and his squad never have to roll for difficult terrain.

**Evade.** The Exarch's saving throw becomes an invulnerable save.

- Jetbikes may not use Fleet of Foot. Eldar jetbikes may always move 6" in the Assault phase (see eldar-jetbike in wargear.yaml).
- The twin-linked shuriken catapults are on the bike; the rider carries the laser lance.

### Vyper Squadron (Codex Eldar 3rd ed.) (p. 14)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 50 | 10 | 10 | 10 | 3 | fast, skimmer, open-topped |

Squad: 1-3 Vypers.

Equipment: twin linked shuriken catapults, shuriken cannon.

Options:
- Any model: one of: scatter laser +5; eldar missile launcher +20; bright lance +15; starcannon +15
- Any model: replace twin linked shuriken catapults with shuriken cannon (+20 pts per model)
- Any model: vehicle upgrades: crystal targeting matrix, spirit stone, holo field, vectored engines, star engines, scythes

- Points are per Vyper.

### Swooping Hawks (Codex Eldar 3rd ed.) (p. 14)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Swooping Hawk | 21 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 9 | 4+ |
| Exarch | 12 | 5 | 5 | 3 | 3 | 1 | 6 | 2 | 9 | 3+ |

Squad: 5-10 Swooping Hawks.

Equipment: lasblaster, plasma grenades, swooping hawk grenade pack, swooping hawk wings.

Options:
- Up to 1 model: becomes Exarch (+12 pts)
- Exarch: one of: power weapon +10; web of skulls and shuriken pistol +20; hawks talon +15. requires option exarch
- Exarch: one of: bounding leap +5; sustained assault +20. requires option exarch

**Bounding Leap.** The Exarch adds D6" to the distance he charges. He must still be within 6" of the enemy to charge at all, but need not stop at the first model in his path if the extra distance carries him to another.

**Sustained Assault.** Every close combat hit the Exarch scores gives him one more attack, and hits from those extra attacks do the same, until he misses. Roll to wound and save for each hit as normal.

- The Exarch's 3+ save bars him from Fleet of Foot (Swooping Hawk Exarchs are not among the exceptions), so a squad with an Exarch cannot run without leaving him behind.
- The entry reads: a power weapon for +10, or exchange the lasblaster for a Web of Skulls and shuriken pistol (+20) or a Hawk's Talon (+15). It is encoded as one choice of three; the wording could also allow the power weapon alongside the Hawk's Talon.
- Wings and Web of Skulls are described on p. 36 (wargear.yaml). The grenade pack is named here but described nowhere in this codex; wargear.yaml holds a provisional reading.
- No Wave Serpent option.

## Heavy Support

### Falcon (Codex Eldar 3rd ed.) (p. 14)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 120 | 12 | 12 | 10 | 3 | fast, skimmer, tank |

Transport note: 6 models; not an Avatar, Wraithlord, Wraithguard or a squad with an anti-grav platform.

Equipment: twin linked shuriken catapults, pulse laser.

Options:
- one of: shuriken cannon +20; scatter laser +25; eldar missile launcher +40; bright lance +35; starcannon +35
- replace twin linked shuriken catapults with shuriken cannon (+20 pts)
- vehicle upgrades: crystal targeting matrix, spirit stone, holo field, vectored engines, star engines, scythes

- The 120 points do not include the compulsory second weapon, so the cheapest Falcon is 140 points.
- A Heavy Support choice in its own right, not a dedicated transport; it may carry any eligible unit of up to 6 models.

### Fire Prism (Codex Eldar 3rd ed.) (p. 15)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 115 | 12 | 12 | 10 | 3 | fast, skimmer, tank |

Equipment: twin linked shuriken catapults, prism cannon.

Options:
- replace twin linked shuriken catapults with shuriken cannon (+20 pts)
- vehicle upgrades: crystal targeting matrix, spirit stone, holo field, vectored engines, star engines, scythes

### Wraithlord (Codex Eldar 3rd ed.) (p. 15)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wraithlord | 75 | 4 | 4 | 5(10) | 8 | 3 | 4 | 2(3) | 10 | 3+ |

Equipment: dreadnought close combat weapon, dreadnought close combat weapon.

Options:
- Each of the two fists holds a flamer or a shuriken catapult
- one of: shuriken cannon +25; scatter laser +30; eldar missile launcher +50; bright lance +45; starcannon +45

**Implacable Advance.** The Wraithlord fires up to two weapons in a turn in which it moved and all of its weapons if it stood still, and it can fire heavy weapons on the move.

- The bracketed Strength 10 and 3 Attacks already include the two Dreadnought close combat weapons.
- Chapter Approved 2003 correction (p. 95, reprinted 2004 p. 111): the Wraithlord must be armed with one of the heavy weapons, at the same prices. The codex as printed makes it optional ('may be armed with one').
- Per the Q&A it strikes at its own Initiative, gets cover saves only from cover at least half its height, and cannot be attacked with krak grenades or melta bombs.
- Too heavily armoured (3+) to use Fleet of Foot. May not ride in a Wave Serpent or Falcon.

### War Walker Squadron (Codex Eldar 3rd ed.) (p. 15)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 30 | 10 | 10 | 10 | 3 | 3 | 5 | 4 | 2 | walker, open-topped |

Squad: 1-3 War Walkers.

Options:
- Any model: one of: shuriken cannon +20; scatter laser +25; eldar missile launcher +45; bright lance +35; starcannon +35

**Energy Field.** A ranged attack that hits the War Walker's front arc with a Strength above 8 counts as Strength 8, and never rolls more than one D6 for armour penetration (melta and ordnance lose their extra dice).
- Attacks from the side or rear, and all close combat attacks, are unaffected.

- The 30 points are the bare walker; each walker must add two weapons from the list, so the cheapest armed War Walker is 70 points.
- The entry does not say the two weapons must differ.
- No vehicle upgrades are listed for War Walkers.

### Support Weapon Battery (Codex Eldar 3rd ed.) (p. 16)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Support Weapon | 20+ | 3 | 3 | 3 | 3 | 1 | 4 | 1 | 8 | 5+ |

Squad: 1-3 support weapons, each crewed by two Guardians.

Equipment: support weapon.

Options:
- Whole squad: one of: d cannon +30; vibro cannon +40; shadow weaver +25
- Any model: Each crewman has a shuriken catapult, or a shuriken pistol and close combat weapon
- Up to 1 model: May be joined by one Warlock from a Farseer's bodyguard (+11 pts). requires army has farseer

**Weapons platform.** Each support weapon has two Guardian crew. One crewman fires the weapon while the other may shoot his own; the weapon may not fire in a turn in which it moved in the Movement phase.
- With one crewman dead the weapon works as normal. With both dead it is useless.
- The platform itself cannot be hit.
- Per the Q&A, line of sight is needed from both a crewman and the weapon (D-cannon and Shadow Weaver need none), and range is measured from the weapon.

- Every weapon in a battery must be the same type.
- Cost per weapon: 20 points for the platform and its two crew, plus the weapon (Q&A) - D-cannon 50, Vibro-cannon 60, Shadow Weaver 45.
- Chapter Approved 2003 correction (p. 95, reprinted 2004 p. 111): the profile row is 'Support Weapon', 20 points per model, so the 20 points are per support weapon as the Q&A rules; the characteristics are unchanged. The codex as printed labels the row 'Guardian'.
- A unit with a support weapon may not use Fleet of Foot. No Wave Serpent option.
- The Vibro-cannon's special rules are on the missing p. 36 (unclear).

### Dark Reapers (Codex Eldar 3rd ed.) (p. 16)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Dark Reaper | 37 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 9 | 4+ |
| Exarch | 18 | 5 | 5 | 3 | 3 | 1 | 6 | 2 | 9 | 3+ |

Squad: 3-5 Dark Reapers.

Equipment: reaper launcher.

Options:
- Up to 1 model: becomes Exarch (+18 pts)
- Exarch: one of: shuriken cannon +5; eldar missile launcher +10. requires option exarch
- Exarch: one of: fast shot +20; crack shot +10. requires option exarch

Transport: wave serpent (squad of 10 or fewer).

**Fast Shot.** The Exarch fires one extra shot with an assault or heavy weapon (Heavy 3 becomes Heavy 4). With a pistol or rapid fire weapon he never counts as having moved.
- Cannot be used in the same turn as Crack Shot.

**Crack Shot.** Targets get no cover save against the Exarch's shots, and he may re-roll failed to-wound rolls when shooting.
- Cannot be used in the same turn as Fast Shot.

- Dark Reapers may never use Fleet of Foot.

## Transport

### Wave Serpent (Codex Eldar 3rd ed.) (p. 12)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 110 | 12 | 12 | 10 | 3 | fast, skimmer, tank |

Transport note: 10 models, or 5 Wraithguard and a Warlock; not an Avatar, Wraithlord or a squad with an anti-grav platform.

Equipment: twin linked shuriken catapults, twin linked shuriken cannons.

Options:
- one of: twin linked scatter lasers +5; twin linked eldar missile launchers +20; twin linked bright lances +15; twin linked starcannons +15
- replace twin linked shuriken catapults with shuriken cannon (+20 pts)
- vehicle upgrades: crystal targeting matrix, spirit stone, vectored engines, star engines, scythes

**Energy Field.** A ranged attack that hits the Wave Serpent's front or side arc with a Strength above 8 counts as Strength 8, and never rolls more than one D6 for armour penetration (melta and ordnance lose their extra dice).
- Attacks from the rear, and all close combat attacks, are unaffected.

- The Wave Serpent may not take a holo-field; the other five vehicle upgrades are allowed.
- A Wraithguard squad fits only as exactly 5 Wraithguard, with or without one Warlock.

## Armoury

**Weapons:** Close combat weapon 1; Shuriken pistol 1; Singing spear 18; Witch blade 15.

**Wargear:** Eldar jetbike 30; Ghosthelm 5; Runes of warding 10; Runes of witnessing 5; Spirit stones 40.

**Farseer psychic powers:** Eldritch storm 35; Fortune 20; Guide 30; Mind war 15.

**Warlock powers:** Conceal 20; Destructor 15; Embolden 10; Enhance 15.

**Vehicle upgrades:** Crystal targeting matrix 30; Holo-field 25; Scythes 10; Spirit stone 10; Star engines 15; Vectored engines 5.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Shuriken pistol | 12" | 4 | 5 | Pistol |
| Shuriken catapult | 12" | 4 | 5 | Assault 2 |
| Shuriken cannon | 24" | 6 | 5 | Heavy 3 |
| Death spinner | 12" | 6 | - | Rapid Fire |
| Exarch death spinner (paired) | 12" | 6 | - | Assault 2 |
| Fusion gun | 12" | 6 | 1 | Assault 1, Melta |
| Firepike | 18" | 8 | 1 | Assault 1, Melta |
| Wraithcannon | 12" | X | 1 | Assault 1 |
| Ranger long rifle | 36" | X | 6 | Heavy 1, Sniper, Pinning |
| Flamer | Template | 4 | 5 | Assault 1 |
| Scatter laser | 36" | 6 | 6 | Heavy D6 |
| Eldar missile launcher (Krak) | 48" | 8 | 3 | Heavy 1 |
| Eldar missile launcher (Plasma) | 48" | 4 | 4 | Heavy 1, Blast, Pinning |
| Bright lance | 36" | 8 | 2 | Assault 1, Lance |
| Starcannon | 36" | 6 | 2 | Heavy 3 |
| Lasblaster | 24" | 3 | 6 | Assault 2 |
| Hawk's Talon | 24" | 4 | 6 | Assault 3 |
| Prism cannon | 60" | 9 | 2 | Heavy 1, Blast |
| Pulse laser | 48" | 8 | 2 | Heavy D3 |
| D-cannon (distort cannon) | G24 | 10 | 2 | Heavy 1, Blast, Barrage |
| Shadow weaver | G48 | 6 | - | Heavy 1, Blast, Barrage, Pinning |
| Vibro cannon | 36" | 4 | - | Heavy 1 |
| Reaper launcher | 48" | 5 | 3 | Heavy 2 |
| Laser lance | n/a | 5 | 5 | Assault 1 |
| Singing spear (thrown) | 12" | Special | n/a | Assault 1 |

## Wargear

- **Banshee mask** (p. 34): In the first round of any assault the wearer strikes before everyone else, whatever the Initiative values and even if not in base contact. It does nothing in later rounds; against an enemy that also always strikes first, both strike together.
- **Biting Blade** (p. 34): Close combat weapon. Each time it wounds an enemy that has more than 1 Wound, roll to wound that enemy again, continuing until a roll fails. Every wound is saved separately.
- **Bright lance** (p. 34): Anti-tank laser that treats any Armour Value above 12 as 12. Profile in weapons.yaml.
- **Diresword** (p. 34): Power weapon. A model with more than 1 Wound that is wounded by it must pass a Leadership test on 2D6 at once or be killed outright.
- **Distort cannon (D-cannon)** (p. 34): Barrage weapon; profile in weapons.yaml. A hit on a vehicle is resolved on the Ordnance damage tables. Two or more in a battery fire as a multiple barrage.
- **Eldar jetbike** (p. 34): Uses the jetbike rules and carries twin-linked shuriken catapults. A model that is not falling back may always move 6" in the Assault phase, in any direction, whether or not an enemy is within 6" and without having to charge.
- **Eldar missile launcher** (p. 34): Fires krak or plasma missiles (profiles in weapons.yaml). A unit that takes casualties from a plasma missile takes a Pinning test.
- **Executioner** (p. 34): Two-handed power weapon: +2 Strength and no armour saves, but it can never be combined with another weapon or pistol for an extra Attack.
- **Firepike** (p. 34): Long-barrelled melta weapon: 2D6 + Strength for armour penetration within half range (9"). Profile in weapons.yaml.
- **Fusion gun** (p. 34): Melta weapon: 2D6 + Strength for armour penetration within half range (6"). Profile in weapons.yaml.
- **Ghosthelm** (p. 34): When the Farseer suffers a Perils of the Warp attack, he ignores it on a D6 roll of 4+. Any Daemon fighting him in close combat halves its Weapon Skill, rounding up.
- **Hawk's Talon** (p. 34): A more powerful lasblaster for a Swooping Hawk Exarch. Profile in weapons.yaml.
- **Haywire grenades** (p. 34): Usable only in an assault against vehicles. The model makes a single attack; if it hits, roll a D6: 1 no effect, 2-5 a glancing hit, 6 a penetrating hit. Against a Dreadnought they only work if it is already immobilised or stunned.
- **Lasblaster** (p. 34): Rapid-firing laser carried by Swooping Hawks. Profile in weapons.yaml.
- **Laser lance** (p. 35): Fired in the Assault phase when the Shining Spears charge, just before they move into contact. All the unit's lances shoot at one unit being charged, using the normal shooting rules, and the casualties count toward that turn's combat result. The bearer also fights at Strength 5 in close combat.
- **Mandiblasters** (p. 35): A special close combat attack made at the model's Initiative +2 by any Scorpion in base contact with, or within 2" of, an enemy: on a D6 roll of 4+ it causes one Strength 4 hit, with armour saves allowed. The model then makes its normal attacks at its normal Initiative.
- **Plasma grenades** (p. 35): Cover gives the enemy no advantage when the bearers charge; everyone fights in Initiative order.
- **Powerblades** (p. 35): Forearm blades that leave both hands free: +1 Attack, which stacks with the bonus for two other close combat weapons (+2 in all). The model's attacks ignore armour saves.
- **Prism cannon** (p. 35): The Fire Prism's main gun. Profile in weapons.yaml.
- **Pulse laser** (p. 35): The Falcon's main gun. Roll a D3 for the number of shots each time it fires. Profile in weapons.yaml.
- **Ranger long rifle** (p. 35): Counts as a sniper rifle. A to-hit roll of 6 makes that shot AP 1.
- **Rune armour** (p. 35): Gives the Farseer or Warlock an invulnerable save (their printed 4+). On a jetbike the model may use either the bike's ordinary 3+ save or the 4+ rune armour save.
- **Runes of warding** (p. 35): An enemy psyker who uses a power while he or his target is within 6" of the Farseer rolls 3D6 for the Psychic test and discards the lowest dice. Psykers who need no Psychic test are unaffected.
- **Runes of witnessing** (p. 35): The Farseer rolls 3D6 for his Psychic tests and discards the highest dice. The two lowest must be used, even if they are a double 1.
- **Scorpion's Claw** (p. 35): A power fist with a built-in shuriken catapult. It may be used as both in the same turn.
- **Shadow Weaver** (p. 35): Barrage weapon that causes Pinning tests; profile in weapons.yaml. Two or more in a battery fire as a multiple barrage.
- **Singing Spear** (p. 35): Thrown weapon that returns to the hand (12", Assault 1) and always wounds on 2+ whatever the target's Toughness. Thrown at a vehicle, its Strength is three times the thrower's, plus D6 for penetration as usual.
- **Spirit stones** (p. 35): The psyker may use two psychic powers each turn instead of one. They must be two different powers.
- **Starcannon** (p. 35): Plasma weapon that does not overheat on a to-hit roll of 1. Profile in weapons.yaml.
- **Swooping Hawk grenade pack** (p. 14): Named in the Swooping Hawks entry (p. 14) but described nowhere in this codex: the wargear list runs from Starcannon straight to Swooping Hawk wings. The provisional reading is Codex Eldar 4th ed.'s: each time the unit arrives by Deep Strike it may drop one large blast marker on an enemy model (scatter D6 inches), Strength 4, AP 5.
- **Swooping Hawk wings** (p. 36): The model moves as if it had a jump pack. A squad with these wings may always deploy by Deep Strike, even in a mission that does not normally allow it.
- **Vibro-cannon** (p. 36): Pick a target point within range and line of sight and roll to hit. On a hit, draw a line from the cannon to that point: every unit the line crosses takes D6 hits (36 inches, Strength 4, no AP, Heavy 1), and a unit that loses a model must take a Pinning test. A vehicle, or anything else with damage tables, takes a single glancing hit with no armour penetration roll. Several cannons in a battery fire one shot together: each extra cannon adds +1 Strength and -1 to the Pinning test.
- **The Wailing Doom** (p. 8): The Avatar's only weapon (p. 8). This codex gives it no rules of its own, so it is a close combat weapon for a monstrous creature and nothing more. Codex Eldar 4th ed. adds a melta shot; that is not used here.
- **Warp jump generator** (p. 36): The model moves up to 12 inches in the Movement phase ignoring all terrain, but may not end in impassable terrain. At the start of the Assault phase the squad may make a second jump of 2D6 inches in a nominated direction; a double removes one model as a casualty and the rest still move. A squad that makes the second jump cannot assault that turn. The unit advances and falls back 3D6 inches, ignoring terrain.
- **Web of Skulls** (p. 36): Thrown as a shooting attack (24 inches, Strength 4, AP 5, Assault 1). After a hit, roll to hit again, and keep going until a roll misses or four hits are scored; no model can be hit more than once. Wound rolls and saves as normal. In close combat it counts as a power weapon.
- **Witch blade** (p. 36): Always wounds on 2+ in close combat (one Wound per hit); armour saves as normal. Against vehicles the bearer's Strength is tripled for armour penetration.
- **Wraithcannon** (p. 36): 12 inches, AP 1, Assault 1, no Strength value. Always wounds on 4+ whatever the Toughness, and a to-wound roll of 6 causes instant death. Against a vehicle, roll a D6 instead of armour penetration: 4 is a glancing hit, 5 or 6 a penetrating hit, whatever the armour value.

### Vehicle upgrades

- **Crystal targeting matrix** (p. 36): The vehicle may shoot during its Movement phase instead of the Shooting phase: move, fire, then finish the move. How many weapons it may fire depends on the total distance moved, before and after shooting.
- **Holo-field** (p. 36): Whenever the opponent rolls on a damage table for the vehicle, he rolls two dice and must apply the lower result.
- **Scythes** (p. 36): An enemy model that rolls a 1 to hit when attacking the vehicle in an assault takes a Strength 5 hit; normal armour saves apply.
- **Spirit stone** (p. 36): On a Crew Shaken result roll a D6: on 4+ the vehicle is unaffected. On a Crew Stunned result roll a D6: on 4 or 5 treat it as Crew Shaken, on 6 ignore it.
- **Star engines** (p. 36): In the Shooting phase the vehicle may move 2D6 inches straight ahead instead of firing any weapons. Not in a turn in which it embarks or disembarks passengers, and not in the same turn as a crystal targeting matrix.
- **Vectored engines** (p. 36): The vehicle may re-roll a failed Difficult Terrain test.

### Unit equipment

- **Chainsword** (p. 10): An ordinary close combat weapon.
- **Close combat weapon** (p. 5): As the rulebook.
- **Power weapon** (p. 10): As the rulebook: ignores armour saves.
- **Melta bombs** (p. 10): As the rulebook.
- **Krak grenades** (p. 12): As the rulebook.
- **Dreadnought close combat weapon** (p. 15): As the rulebook. Each Wraithlord fist also holds a flamer or a shuriken catapult.
- **Heavy weapon platform (anti-grav platform)** (p. 13): See the Guardian Defender Squad entry.
- **Support weapon platform** (p. 16): See the Support Weapon Battery entry.
- **Cameleoline cloak** (p. 11): See the Rangers entry.
- **Staff of Ulthamar** (p. 39): See Eldrad Ulthran in characters.yaml.
- **Spear of Teuthlas** (p. 40): A singing spear with an 18" range. See Iyanna Arienal in characters.yaml.
- **Armour of Vaul** (p. 40): See Iyanna Arienal in characters.yaml.
- **The Maugetar** (p. 42): Maugan Ra's weapon: a shuriken cannon with a built-in Executioner.
- **The Silent Death** (p. 42): Jain Zar's weapon: as a Web of Skulls, at Strength 5.
- **Scorpion's Bite** (p. 42): Karandras's mandiblaster; its attacks are Strength 5.
- **Fire Axe** (p. 43): Fuegan's power weapon; +1 Strength.
- **Sword of Asur** (p. 43): Asurmen's Diresword; he re-rolls misses in close combat.

## Psychic powers

- A Farseer must buy between one and four Farseer powers (pp. 5, 8).
- A Warlock may buy a single Warlock power (pp. 5, 9).
- A psyker uses one power per turn; a Farseer with spirit stones may use two different powers per turn (p. 35).
- Farseer powers work as described in the Psychic Powers section of the rulebook unless their entry says otherwise (p. 37).
- A Warlock's power is permanently in effect and needs no Psychic test. It still counts as a psychic power in every other way (it cannot affect an enemy immune to psychic powers) and the Warlock counts as a psyker (p. 37).

- **Eldritch Storm** (+35 pts): Used in the Shooting phase instead of firing a weapon. Place the large Ordnance Blast template on an enemy unit within 18 inches; every model touched takes a Strength 3 hit with no AP, and the unit must pass a Pinning test.
- **Fortune** (+20 pts): Used at the start of the Eldar turn on one Eldar unit with a model within 6 inches of the Farseer (his own unit is allowed). That unit may re-roll failed armour and cover saves until the start of the next Eldar turn.
- **Guide** (+30 pts): Used at the start of the Eldar turn on one Eldar unit with a model within 6 inches of the Farseer (his own unit is allowed). That unit may re-roll missed shooting to-hit rolls until the start of the next Eldar turn.
- **Mind War** (+15 pts): Used in the Shooting phase instead of firing a weapon, against one enemy model within 18 inches and in line of sight. Each player rolls a D6 and adds his model's Leadership; the target loses one Wound for each point the Farseer wins by, with no armour save.
- **Conceal** (+20 pts): The Warlock's whole squad has a 5+ cover save.
- **Destructor** (+15 pts): Used in the Shooting phase instead of firing a weapon, as a normal shooting attack with the flamer template: Strength 5, AP 4, Assault 1.
- **Embolden** (+10 pts): The Warlock and his squad may re-roll failed Morale checks and Pinning tests.
- **Enhance** (+15 pts): Every model in the Warlock's squad, the Warlock included, has +1 Weapon Skill and +1 Initiative. Not cumulative.

