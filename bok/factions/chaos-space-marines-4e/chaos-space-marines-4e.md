# Chaos Space Marines: Codex Chaos Space Marines 4th ed.

A period army list for play under the 4th edition rules. Source: codex-chaos-space-marines-4e. Strategy Rating 2. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Marks of Chaos** (p. 25). A model may be claimed by one of the four gods and gains that god's bonus. Characters buy a Mark in their own entry; a squad gains one through its Icon; the cult troops have theirs built in.
- Mark of Khorne: +1 Attack.
- Mark of Tzeentch: +1 to an invulnerable save (never better than 2+); a model with no invulnerable save gains one of 5+.
- Mark of Nurgle: +1 Toughness. Like a bike's bonus, it is ignored when working out Instant Death.
- Mark of Slaanesh: +1 Initiative.
- A model has at most one Mark (each entry offers "one of the following").
- A Mark is needed for a god's own psychic power, Daemon Weapon and Daemonic Steed, and a psyker with the Mark of Tzeentch may use two powers a turn (p. 88).
- Prices are per entry; see marks_for_characters and squad_icons in armoury.yaml.

**Mark of Khorne** (p. 25). The model has +1 Attack.
- Daemon Prince 10, Chaos Lord 10 (also in Terminator armour). A Sorcerer cannot take it, and a Daemon Prince with it cannot be a psyker.
- Squads gain it from an Icon of Khorne. Khorne Berzerkers and Khârn have it in their profiles.

**Mark of Tzeentch** (p. 25). The model's invulnerable save improves by one (2+ at best); with no invulnerable save it gains a 5+.
- Daemon Prince 20, Chaos Lord 15, Sorcerer 30.
- A psyker with it may attempt two psychic powers per player turn, but not two that both count as firing a weapon (p. 88), and may buy one more power than normal.
- Squads gain it from an Icon of Tzeentch. Thousand Sons and Ahriman have it included (4+ invulnerable).

**Mark of Nurgle** (p. 25). The model has +1 Toughness, which does not count for Instant Death (the same way a bike's bonus is treated).
- Daemon Prince 20, Chaos Lord 20, Sorcerer 20.
- Squads gain it from an Icon of Nurgle. Plague Marines and Typhus have it in their profiles, printed 4(5).

**Mark of Slaanesh** (p. 25). The model has +1 Initiative.
- Daemon Prince 5, Chaos Lord 5, Sorcerer 5.
- Squads gain it from an Icon of Slaanesh. Noise Marines and Lucius have it in their profiles.

**Icons of Chaos** (p. 81). An Icon is a beacon. Terminator-armoured models and Obliterators that Deep Strike within 6" of an Icon bearer do not scatter, and Summoned Lesser Daemons can only arrive within 6" of one.
- If the bearer is in a transport the 6" is measured from the vehicle.
- The Icon must already be on the table at the start of the turn it is used.
- It helps only Terminator armour, Obliterators and Lesser Daemons; not jump packs or any other way of arriving.
- Personal Icon: this beacon effect only.
- Squad Icons add a second effect, lost if the bearer is killed: Chaos Glory lets the unit re-roll failed Morale checks; the Icons of Khorne, Nurgle, Slaanesh and Tzeentch give that god's Mark to every model in the unit except independent characters who have joined it.
- A squad may be given one Icon, carried by one model. Prices differ by unit; see squad_icons in armoury.yaml.

**Summoned Daemons** (p. 61). Daemon units are bought outside the Force Organisation chart and always start in Reserve, even in missions that do not use Reserves. They appear by possession (Greater Daemon) or next to an Icon (Lesser Daemons).
- On the turn they arrive they do nothing more in the Movement phase but may otherwise act normally, and may assault that same turn.
- Greater Daemon: when it becomes available the player picks one of his own Champions (any squad champion), Aspiring Sorcerers, Sorcerers or Chaos Lords on the table, removes that model and puts the Greater Daemon in its place.
- If no suitable model is on the table the Greater Daemon is destroyed. A model that arrived from Reserve this turn cannot be the host.
- Host inside a transport: the Daemon is placed within 2" of an access point. Host in close combat: the Daemon is placed as near as possible to where it stood, but at least 1" from enemy models.
- Lesser Daemons: arrive as a Deep Striking unit, first model within 6" of an Icon of Chaos (or of the vehicle carrying it), with no scatter roll.
- If no Icon is on the table when the unit becomes available it is destroyed. Icons of units that arrived from Reserve this turn cannot be used.
- Summoned Daemons can never ride in a Chaos Rhino or Chaos Land Raider (pp. 42, 44).

**Daemon Weapons** (p. 93). A two-handed power weapon that adds D6 Attacks, rolled each time the bearer is about to attack. On a 1 the Daemon rebels - no attacks this round and the bearer takes one wound with no armour save. A further power depends on the bearer's Mark.
- Only a Chaos Lord may buy one: 40 points in power armour, 25 in Terminator armour (replacing his power weapon).
- No Mark - Daemon Weapon: +1 Strength in close combat.
- Khorne - Bloodfeeder: 2D6 extra Attacks instead of D6; if either dice is a 1 he does not attack and takes one wound (one wound only, even on a double 1).
- Nurgle - Plaguebringer: his attacks are Poisoned and wound on 4+.
- Tzeentch - Deathscreamer: may also be fired in the Shooting phase, 24" S4 AP3 Assault D6; if the number of shots rolled is 1 no shots are fired and he takes a wound with no armour save.
- Slaanesh - Blissgiver: any wound it causes inflicts Instant Death whatever the target's Toughness.
- Abaddon's Drach'nyen and Typhus's Manreaper are Daemon Weapons with their own extra rules (pp. 46, 55).

**Daemonic Steeds** (p. 86). A Chaos Lord or Sorcerer may ride his god's steed for 30 points, but only if he has that god's Mark. Every steed gives +1 Attack and one further effect.
- Mount of Slaanesh: the rider's unit type changes from Infantry to Cavalry.
- Disc of Tzeentch: the rider's unit type changes from Infantry to Jump Infantry.
- Juggernaut of Khorne: also +1 Strength; cannot be carried in transports, as if it were Cavalry.
- Palanquin of Nurgle: also +1 Wound; may not ride in a Chaos Rhino, and counts as two models in a Chaos Land Raider.
- A Sorcerer cannot take the Mark of Khorne, so the Juggernaut is in practice for Chaos Lords only.
- Not available in Terminator armour (pp. 92-93).

**Eternal Warrior** (p. 32). The model is immune to the Instant Death rule.
- Printed for the Daemon Prince. Abaddon's Mark of Chaos Ascendant gives the same immunity (p. 46).

**Individual Characters** (p. 91). Abaddon, Fabius Bile, Huron Blackheart, Typhus, Khârn, Ahriman and Lucius are unique; an army may include each of them only once.
- Each takes an HQ choice. The book sets no points minimum and asks no permission from the opponent.

**Chaos psykers** (p. 88). A psyker may attempt one psychic power per turn. One with the Mark of Tzeentch may attempt two per player turn, but not two that both count as firing a weapon.
- Psykers in this list: Sorcerers, Aspiring Sorcerers of the Thousand Sons, Daemon Princes that buy a power (never with the Mark of Khorne), Ahriman, Typhus and Huron Blackheart.
- Powers and prices are in psychic.yaml.

**Using the army list** (p. 89). Pick the army to an agreed points total using the Force Organisation chart of the mission. Every upgrade taken must be shown on the model.
- Standard Missions chart: 1 HQ and 2 Troops compulsory; up to 1 more HQ, 4 more Troops, 3 Elites, 3 Fast Attack and 3 Heavy Support.
- A model or vehicle that is not part of a squad or squadron is a single choice.
- A Summoned Greater Daemon and Summoned Lesser Daemons are chosen on top of the chart's minimums and maximums.
- Combat Patrol armies are always 400 points; Standard Missions are 500 points or more. The list may be used with other missions but was balanced for these two.

## HQ

### Daemon Prince (Codex Chaos Space Marines 4th ed.) (p. 92)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Daemon Prince | 110 | 7 | 5 | 6 | 5 | 4 | 5 | 4 | 10 | 3+ |

Equipment: close combat weapon.

Options:
- Whole squad: add wings (+20 pts)
- Whole squad: One Mark of Chaos
- Whole squad: Unless it has the Mark of Khorne it may become a psyker by taking one power (up to two with the Mark of Tzeentch).

- Always counts as armed with a single close combat weapon; it has no other wargear and no access to Daemon Weapons or Steeds.
- The entry does not call it an Independent Character (the Lord and Sorcerer entries do).
- Nurgle's Rot, Bolt of Change and Lash of Submission need the matching Mark.

### Chaos Lord (Codex Chaos Space Marines 4th ed.) (p. 92)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Lord | 90 | 6 | 5 | 4 | 4 | 3 | 5 | 3 | 10 | 3+ |

Equipment: power armour, bolt pistol, close combat weapon, frag grenades, krak grenades.

Options:
- Whole squad: One Mark of Chaos (same prices in Terminator armour)
- Whole squad: replace bolt pistol with plasma pistol (+15 pts)
- Whole squad: one of: power weapon +15; power fist +25; lightning claw +25; lightning claws pair +30; daemon weapon +40
- Whole squad: One of: twin-linked bolter or combi-weapon
- Whole squad: add meltabombs (+5 pts)
- Whole squad: add personal icon (+5 pts)
- Whole squad: One of: jump pack/wings, bike or Daemonic Steed
- Whole squad: Replace all wargear with Terminator armour, twin-linked bolter and power weapon. Only the Terminator options, the Mark and the Personal Icon may then be taken. (+30 pts)
- Whole squad: replace twin linked bolter with combi weapon (+5 pts). requires option terminator-armour
- Whole squad: one of: power fist +10; chainfist +15; lightning claw +10; daemon weapon +25. requires option terminator-armour
- Whole squad: replace twin linked bolter, power weapon with lightning claws pair (+10 pts). requires option terminator-armour

- An independent character.
- In Terminator armour his save is 2+ with the armour's 5+ invulnerable save; he may always Deep Strike and never makes a Sweeping Advance (p. 86).
- The Daemon Weapon takes the form set by his Mark (p. 93); a Daemonic Steed needs the Mark of its god (p. 86).
- As printed the pair of lightning claws replaces only the close combat weapon; the Raptor and Chosen entries have a pair replace pistol and weapon together.
- A Chaos Lord in power armour with no upgrades is 90 points; in Terminator armour 120.

### Chaos Sorcerer (Codex Chaos Space Marines 4th ed.) (p. 93)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Sorcerer | 100 | 5 | 5 | 4 | 4 | 3 | 5 | 3 | 10 | 3+ |

Equipment: power armour, bolt pistol, force weapon, frag grenades, krak grenades.

Options:
- Whole squad: A psyker; must have one power. The Mark of Tzeentch allows one more, and a Familiar one more again.
- Whole squad: One Mark of Chaos (no Mark of Khorne)
- Whole squad: replace bolt pistol with plasma pistol (+15 pts)
- Whole squad: add meltabombs (+5 pts)
- Whole squad: add personal icon (+5 pts)
- Whole squad: add familiar (+5 pts)
- Whole squad: One of: jump pack/wings, bike or Daemonic Steed
- Whole squad: Replace all wargear with Terminator armour, twin-linked bolter and force weapon. He keeps every option except melta bombs, plasma pistol, jump pack/wings, bike and Daemonic Steed. (+15 pts)
- Whole squad: replace twin linked bolter with combi weapon (+5 pts). requires option terminator-armour

- An independent character. Unlike the Chaos Lord he is not Fearless.
- The cheapest legal Sorcerer is 110 points (100 plus Doombolt).
- Force weapon: as in the rulebook (p. 31).
- In Terminator armour his save is 2+ with a 5+ invulnerable save (the same value he already has).

### Summoned Greater Daemon (0-1) (p. 102)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Summoned Greater Daemon | 100 | 8 | 0 | 6 | 6 | 4 | 4 | 5 | 10 | - |

Equipment: close combat weapon.

- The army may include one. It uses no Force Organisation selection but is otherwise treated as an HQ unit.
- It starts in Reserve and enters by possessing a Champion, Aspiring Sorcerer, Sorcerer or Chaos Lord, who is removed (p. 61).
- No god is named and it has no options; it cannot be carried in transports.

### Abaddon the Despoiler (Codex Chaos Space Marines 4th ed.) (p. 90)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Abaddon | 275 | 7 | 5 | 4 | 4 | 4 | 6 | 4 | 10 | 2+ |

Equipment: terminator armour, twin linked bolter, personal icon, drachnyen, talon of horus.

**Mark of Chaos Ascendant.** Abaddon bears all four Marks at once. The Tzeentch part raises his Terminator armour's invulnerable save to 4+; the other bonuses are already in his profile. He is also immune to Instant Death.

**Daemon Sword Drach'nyen and Talon of Horus.** Together they count as one Daemon Weapon that doubles his Strength (to 8) instead of adding +1, and he may re-roll every failed roll to wound in close combat.
- As a Daemon Weapon it is a two-handed power weapon and adds D6 Attacks each round; on a 1 he does not attack and takes a wound with no armour save (p. 93).

- An independent character in Terminator armour (Deep Strike allowed, no Sweeping Advance, p. 86).

### Fabius Bile (Codex Chaos Space Marines 4th ed.) (p. 90)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Fabius Bile | 160 | 5 | 4 | 5 | 4 | 3 | 4 | 5 | 10 | 3+ |

Equipment: power armour, rod of torment, xyclos needler, bolt pistol, frag grenades, krak grenades, chirurgeon.

**Enhanced Warriors.** If Fabius Bile is in the army, any number of Chaos Space Marine squads may be enhanced for +3 points per model. After both sides deploy and before the first turn, roll a D6 for each enhanced squad.

- An independent character. He has no invulnerable save.
- He is not listed with a Mark of Chaos.

### Huron Blackheart (p. 90)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Huron | 170 | 6 | 5 | 4 | 4 | 3 | 5 | 3 | 10 | 3+ |

Equipment: power armour, power weapon, frag grenades, krak grenades, personal icon, tyrants claw.

**The Hamadrya.** Huron's pet is treated as a Familiar, except that what it does is make him a psyker with the Warptime power.

- An independent character.
- The Tyrant's Claw is a power fist with a built-in heavy flamer (p. 57).

### Typhus (Codex Chaos Space Marines 4th ed.) (p. 90)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Typhus | 225 | 5 | 5 | 4 | 4 | 4 | 5 | 3 | 10 | 2+ |

Equipment: terminator armour, personal icon, manreaper.

**Herald of Nurgle.** Typhus is a psyker with Wind of Chaos and Nurgle's Rot. He passes his Psychic tests for these two powers automatically, so he never suffers Perils of the Warp from them.

**Manreaper.** Both a Daemon Weapon and a force weapon. It works as a normal Daemon Weapon, and a model it wounds but does not kill can be slain by a successful Psychic test, as for a force weapon.
- He may take that test even in a turn in which he has used one of his psychic powers.
- As Typhus has the Mark of Nurgle, 'a normal Daemon Weapon' is read as the Plaguebringer (Poisoned, wounds on 4+); the book does not spell this out.

**Destroyer Hive.** Typhus counts as using frag grenades and blight grenades.

- An independent character in Terminator armour (Deep Strike allowed, no Sweeping Advance, p. 86).

### Khârn the Betrayer (p. 91)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Khârn | 165 | 7 | 5 | 5 | 4 | 3 | 5 | 5 | 10 | 3+ |

Equipment: power armour, plasma pistol, frag grenades, krak grenades, gorechild, personal icon.

**Gorechild.** Khârn's close combat attacks always hit on 2+. Gorechild is a power weapon, and against vehicles he adds an extra D6 to armour penetration.

**The Betrayer.** Each of Khârn's close combat to-hit rolls of 1 hits his own side. Those hits are resolved, with his weapon and profile, on a random friendly unit in the same combat; if there is none they simply miss.

**Blessing of the Blood God.** Khârn is immune to the effects of psychic powers, and force weapons count as ordinary power weapons against him.

- An independent character.

### Ahriman (p. 91)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ahriman | 250 | 5 | 5 | 4 | 4 | 3 | 5 | 3 | 10 | 3+ |

Equipment: power armour, inferno bolt pistol, frag grenades, krak grenades, personal icon, black staff of ahriman.

**Master of Sorcery.** Ahriman has five psychic powers - Doombolt, Warptime, Wind of Chaos, Gift of Chaos and Bolt of Change.

**The Black Staff of Ahriman.** A force weapon that lets Ahriman take up to three Psychic tests in a turn (one of them may be for the staff's force-weapon kill). He may use several powers that count as firing a weapon in one Shooting phase, but all must target the same unit.

- An independent character.
- His bolt pistol fires Inferno Bolts: AP 3 instead of 5 (rule text with the Thousand Sons entry).

### Lucius the Eternal (Codex Chaos Space Marines 4th ed.) (p. 91)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Lucius | 160 | 7 | 5 | 4 | 4 | 3 | 6 | 3 | 10 | 3+ |

Equipment: frag grenades, krak grenades, power weapon, personal icon, lash of torment, doom siren, armour of shrieking souls.

**Armour of Shrieking Souls.** Each time Lucius passes a power armour save or invulnerable save in close combat, the unit that caused the wound at once takes a Strength 4 hit that ignores armour saves.

**Lash of Torment.** Counts as a close combat weapon, and every model in base contact with Lucius has its Attacks reduced by 1, to a minimum of 1.

- An independent character.
- Printed with a 'Power Sword' (a power weapon). His wargear list has no power armour line; the Armour of Shrieking Souls is his power armour (3+ save).

## Elites

### Chosen Chaos Space Marines (p. 94)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Chosen | 18 | 4 | 4 | 4 | 4 | 1 | 4 | 1 | 10 | 3+ |
| Aspiring Champion | +10 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 10 | 3+ |

Equipment: power armour, bolt pistol, frag grenades, krak grenades, close combat weapon, bolter.

Options:
- Up to 1 model: becomes Aspiring Champion (+10 pts)
- Up to 1 model: One model may carry one Icon
- Any model: add meltabombs (+5 pts per model)
- Up to 1 model: one of: heavy bolter +15; missile launcher +20; autocannon +20; lascannon +35; flamer +5; meltagun +10; plasma gun +15
- Up to 4 models: Up to four models may each choose ONE of these: a plasma pistol; a close combat weapon upgrade; a pair of lightning claws; or a bolter replacement.

Transport: chaos rhino.

- The entry does not say whether the 'one model' weapon and the 'up to four models' upgrades can fall on the same model; they are separate bullets.
- A squad with an Icon of a god has that god's Mark on every model.

### Chaos Terminators (Codex Chaos Space Marines 4th ed.) (p. 94)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Terminator | 30 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 10 | 2+ |
| Terminator Champion | +10 | 4 | 4 | 4 | 4 | 1 | 4 | 3 | 10 | 2+ |

Equipment: terminator armour, power weapon, twin linked bolter.

Options:
- Any model: Any number of models may be upgraded to Terminator Champions. (+10 pts per model)
- Up to 1 model: One model may carry one Icon
- Any model: one of: lightning claw +10; power fist +10; chainfist +15
- Any model: replace twin linked bolter with combi weapon (+5 pts per model)
- Any model: replace twin linked bolter, power weapon with lightning claws pair (+10 pts per model)
- Up to 1 model: one of: reaper autocannon +25; heavy flamer +5
- Up to 1 model: At full strength (10 models) a second model may take one of the heavy weapons.. requires size min 10

Transport: chaos land raider.

- Deep Strike: Terminator armour lets them start in Reserve and Deep Strike even when the mission does not use the rule (p. 86).
- The 5+ invulnerable save is the Terminator armour's.
- In a Chaos Land Raider each Terminator counts as two models; they cannot ride in a Chaos Rhino.

### Possessed Chaos Space Marines (Codex Chaos Space Marines 4th ed.) (p. 95)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Possessed | 26 | 4 | 4 | 5 | 4 | 1 | 4 | 2 | 10 | 3+ |
| Possessed Champion | +10 | 4 | 4 | 5 | 4 | 1 | 4 | 3 | 10 | 3+ |

Equipment: power armour, close combat weapon.

Options:
- Up to 1 model: becomes Possessed Champion (+10 pts)
- Up to 1 model: One model may carry one Icon

Transport: chaos rhino.

**Daemonkin.** After deployment at the start of each game, roll a D6 for the unit on the Possessed Abilities table. The unit has that rule or equipment for the whole game.
- A roll of 1 gives Scouts after deployment has finished; how the Scout move then applies is not explained.
- On a 4 their close combat attacks are Rending; on a 6 they count as armed with power weapons.

- Possessed count as armed with a single close combat weapon.
- The Icon of Chaos Glory is printed as 'Glory for 5 pts' here, half the price other squads pay; read from the image at 200 dpi.
- The upgrade line calls the champion an 'Aspiring Champion'; the profile is headed 'Possessed Champion'.

### Chaos Dreadnought (Codex Chaos Space Marines 4th ed.) (p. 95)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 90 | 12 | 12 | 10 | 4 | 4 | 6 | 4 | 3 | walker |

Equipment: smoke launchers, searchlight, dreadnought close combat weapon, twin linked bolter.

Options:
- Whole squad: The other arm MUST carry one of these.
- Whole squad: add extra armour (+15 pts)
- Whole squad: A single twin-linked bolter may be upgraded to a heavy flamer. (+5 pts)
- Whole squad: One close combat arm, with its twin-linked bolter, may be replaced with a missile launcher. (free)

**Crazed.** At the start of each Chaos Movement phase roll a D6 for every Dreadnought that is not locked in combat.

- The cheapest legal Dreadnought is 100 points: 90 plus the compulsory second arm (multi-melta or second close combat arm, 10).
- With no close combat arm left (missile launcher plus a gun arm) its Attacks drop to 2 and it no longer has a Dreadnought close combat weapon.
- The book prints no squadron size: one Dreadnought per Elites choice.

## Troops

### Chaos Space Marines (Codex Chaos Space Marines 4th ed.) (p. 96)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Space Marine | 15 | 4 | 4 | 4 | 4 | 1 | 4 | 1 | 9 | 3+ |
| Aspiring Champion | +15 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 10 | 3+ |

Equipment: power armour, bolt pistol, frag grenades, krak grenades, close combat weapon, bolter.

Options:
- Up to 1 model: becomes Aspiring Champion (+15 pts)
- Aspiring Champion: one of: twin linked bolter +5; combi weapon +10. requires option champion
- Aspiring Champion: one of: power weapon +15; power fist +25. requires option champion
- Aspiring Champion: replace bolt pistol with plasma pistol (+15 pts). requires option champion
- Aspiring Champion: add meltabombs (+5 pts). requires option champion
- Up to 1 model: One model may carry one Icon
- Up to 1 model: One Chaos Space Marine may swap his bolt pistol for a plasma pistol, or instead swap his bolter for a special weapon.
- Up to 1 model: With ten or more models a second Chaos Space Marine may swap his bolter for a heavy or special weapon.. requires size min 10
- Whole squad: Only if Fabius Bile is in the army (p. 53). (+3 pts per model). requires army includes fabius-bile

Transport: chaos rhino.

- Every model carries bolter, bolt pistol and close combat weapon.
- A squad with an Icon of a god has that god's Mark on every model.

### Plague Marines (Codex Chaos Space Marines 4th ed.) (p. 97)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Plague Marine | 23 | 4 | 4 | 4 | 4 | 1 | 3 | 1 | 9 | 3+ |
| Plague Champion | +15 | 4 | 4 | 4 | 4 | 1 | 3 | 2 | 10 | 3+ |

Equipment: power armour, bolter, blight grenades, frag grenades, krak grenades, close combat weapon, bolt pistol.

Options:
- Up to 1 model: add personal icon (+5 pts)
- Up to 1 model: becomes Plague Champion (+15 pts)
- Plague Champion: one of: power weapon +15; power fist +25. requires option champion
- Plague Champion: replace bolt pistol with plasma pistol (+15 pts). requires option champion
- Plague Champion: one of: twin linked bolter +5; combi weapon +10. requires option champion
- Plague Champion: add meltabombs (+5 pts). requires option champion
- Up to 2 models: Up to two Plague Marines may swap the bolt pistol for a plasma pistol, or swap the bolter for a special weapon.

Transport: chaos rhino.

**Blight Grenades.** Enemy units assaulting Plague Marines do not gain their bonus Attacks for charging.

### Noise Marines (Codex Chaos Space Marines 4th ed.) (p. 97)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Noise Marine | 20 | 4 | 4 | 4 | 4 | 1 | 5 | 1 | 9 | 3+ |
| Noise Champion | +15 | 4 | 4 | 4 | 4 | 1 | 5 | 2 | 10 | 3+ |

Equipment: power armour, bolt pistol, frag grenades, krak grenades, close combat weapon, bolter.

Options:
- Up to 1 model: becomes Noise Champion (+15 pts)
- Noise Champion: one of: power weapon +15; power fist +25. requires option champion
- Noise Champion: add doom siren (+15 pts). requires option champion
- Noise Champion: add meltabombs (+5 pts). requires option champion
- Up to 1 model: add personal icon (+5 pts)
- Any model: replace bolter with sonic blaster (+5 pts per model)
- Up to 1 model: replace bolter with blastmaster (+40 pts)

Transport: chaos rhino.

- Unlike the other champions, the Noise Champion is offered no plasma pistol, twin-linked bolter or combi-weapon.
- Sonic weapon profiles are on p. 39 (weapons.yaml).

### Khorne Berzerkers (Codex Chaos Space Marines 4th ed.) (p. 98)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Berzerker | 21 | 5 | 4 | 4 | 4 | 1 | 4 | 2 | 9 | 3+ |
| Skull Champion | +15 | 5 | 4 | 4 | 4 | 1 | 4 | 3 | 10 | 3+ |

Equipment: power armour, bolt pistol, frag grenades, krak grenades, close combat weapon.

Options:
- Up to 1 model: becomes Skull Champion (+15 pts)
- Skull Champion: one of: power weapon +15; power fist +25. requires option champion
- Skull Champion: replace bolt pistol with plasma pistol (+15 pts). requires option champion
- Skull Champion: add meltabombs (+5 pts). requires option champion
- Up to 1 model: add personal icon (+5 pts)
- Up to 2 models: replace bolt pistol with plasma pistol (+15 pts per model)

Transport: chaos rhino (squad of 10 or fewer).

- Berzerkers carry no bolters.
- The squad may take a Chaos Rhino only if it numbers ten models or fewer.

### Thousand Sons (Codex Chaos Space Marines 4th ed.) (p. 98)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Thousand Son | 23 | 4 | 4 | 4 | 4 | 1 | 4 | 1 | 9 | 3+ |
| Aspiring Sorcerer | 60 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 10 | 3+ |

Squad: 1 Aspiring Sorcerer and 4-19 Thousand Sons Chaos Space Marines.

Equipment: power armour; Thousand Son: power armour, inferno bolter; Aspiring Sorcerer: power armour, inferno bolt pistol, force weapon.

Options:
- Aspiring Sorcerer: The Aspiring Sorcerer is a psyker and must be given one power.
- Aspiring Sorcerer: add meltabombs (+5 pts)
- Up to 1 model: add personal icon (+5 pts)

Transport: chaos rhino.

**The Sorcerer Commands.** The Aspiring Sorcerer leads the squad and is a psyker. If he is killed, the Thousand Sons roll only one dice for their Slow and Purposeful movement, unless an independent character with the Mark of Tzeentch has been with the squad since the start of the turn.
- The Aspiring Sorcerer himself is not Slow and Purposeful.

**Inferno Bolts.** The Thousand Sons' bolters and the Aspiring Sorcerer's bolt pistol are AP 3 instead of AP 5.
- Ahriman's bolt pistol has the same ammunition (p. 51).

- The Aspiring Sorcerer costs a flat 60 points (not an upgrade price) plus his compulsory power, so the smallest squad is 60 + 10 + 4 x 23 = 162 points.
- The 4+ invulnerable save already includes the Mark of Tzeentch. With that Mark the Sorcerer could use two powers a turn, but he may only buy one.
- The army list writes '+4 Invunerable save'; p. 37 has 4+.

### Summoned Lesser Daemons (p. 102)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Summoned Lesser Daemon | 13 | 4 | 0 | 4 | 4 | 1 | 4 | 2 | 10 | - |

Equipment: close combat weapon.

- Any number of units. They use no Force Organisation selection but are otherwise treated as a Troops unit.
- They start in Reserve and must arrive within 6" of an Icon of Chaos; with no Icon on the table the unit is destroyed (p. 61).
- No god is named and they have no options; they cannot be carried in transports.
- The entry heading prints 'Cost: 13 points'; the profile box shows it is 13 per model.

## Fast Attack

### Chaos Bikers (p. 99)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Biker | 33 | 4 | 4 | 4 | 4 | 1 | 4 | 1 | 9 | 3+ |
| Biker Champion | +15 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 10 | 3+ |

Equipment: power armour, bolt pistol, frag grenades, krak grenades, close combat weapon, chaos bike, twin linked bolter.

Options:
- Up to 1 model: One model may carry one Icon
- Up to 2 models: Up to two Chaos Bikers may swap the close combat weapon for a special weapon.
- Up to 1 model: becomes Biker Champion (+15 pts)
- Biker Champion: one of: power weapon +15; power fist +25. requires option champion
- Biker Champion: replace bolt pistol with plasma pistol (+15 pts). requires option champion
- Biker Champion: add meltabombs (+5 pts). requires option champion

- Each bike mounts a twin-linked bolter.
- A squad with an Icon of Nurgle is Toughness 4(6) by the Mark's wording; neither bonus counts for Instant Death.

### Chaos Raptors (Codex Chaos Space Marines 4th ed.) (p. 99)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Raptor | 20 | 4 | 4 | 4 | 4 | 1 | 4 | 1 | 9 | 3+ |
| Aspiring Champion | +15 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 10 | 3+ |

Equipment: power armour, bolt pistol, frag grenades, krak grenades, close combat weapon.

Options:
- Up to 1 model: becomes Aspiring Champion (+15 pts)
- Aspiring Champion: replace bolt pistol with plasma pistol (+15 pts). requires option champion
- Aspiring Champion: add meltabombs (+5 pts). requires option champion
- Aspiring Champion: one of: power weapon +15; power fist +25. requires option champion
- Aspiring Champion: replace bolt pistol, close combat weapon with lightning claws pair (+25 pts). requires option champion
- Up to 1 model: One model may carry one Icon
- Up to 2 models: Up to two Raptors may swap the pistol for a plasma pistol, or take a special weapon.. The entry says the plasma pistol replaces the pistol but that the Raptor may 'take' a plasma gun, meltagun or flamer, without saying what it replaces. Recorded as replacing the bolt pistol, like the plasma pistol.

- Deep Strike is their only printed special rule (p. 34): they may be held in Reserve and Deep Strike.
- The wargear list does not name a jump pack; the unit type (Jump Infantry) carries it.

### Chaos Spawn (Codex Chaos Space Marines 4th ed.) (p. 99)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Spawn | 40 | 3 | 0 | 5 | 5 | 3 | 3 | D6 | 10 | - |

**Mindless.** A unit of Spawn must always move as far as it can towards the closest enemy and must try to assault it. Each Spawn rolls D6 for its Attacks every time it is about to attack. Spawn units never count as scoring.

- Any number of units. They use no Force Organisation selection but are otherwise treated as Fast Attack.
- All the Spawn in the army must be split into as few units as possible (units of three, with at most one smaller unit).
- A Spawn created by Gift of Chaos is a separate free model worth 40 Victory Points (p. 88).

## Heavy Support

### Chaos Havocs (Codex Chaos Space Marines 4th ed.) (p. 100)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Havoc | 15 | 4 | 4 | 4 | 4 | 1 | 4 | 1 | 9 | 3+ |
| Aspiring Champion | +15 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 10 | 3+ |

Equipment: power armour, bolt pistol, frag grenades, krak grenades, close combat weapon, bolter.

Options:
- Up to 1 model: becomes Aspiring Champion (+15 pts)
- Aspiring Champion: one of: twin linked bolter +5; combi weapon +10. requires option champion
- Aspiring Champion: replace bolt pistol with plasma pistol (+15 pts). requires option champion
- Aspiring Champion: add meltabombs (+5 pts). requires option champion
- Aspiring Champion: one of: power weapon +15; power fist +25. requires option champion
- Up to 1 model: One model may carry one Icon
- Up to 4 models: Up to four Havocs may swap the bolter for a heavy or special weapon.

Transport: chaos rhino.

- The Summary (p. 104) has no separate Havoc line; the profile is the Chaos Space Marine's.

### Obliterator Cult (Codex Chaos Space Marines 4th ed.) (p. 100)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Obliterator | 75 | 4 | 4 | 4 | 4 | 2 | 4 | 2 | 9 | 2+ |

Equipment: power fist, obliterator weapons.

**Obliterator Weapons.** In each Shooting phase Obliterators fire one weapon from their list, and the whole squad must choose the same one.
- Lascannon, multi-melta, plasma cannon, twin-linked plasma gun, twin-linked meltagun or twin-linked flamer.

- Deep Strike is a printed special rule; within 6" of an Icon they do not scatter (p. 81).
- Each has a single power fist.
- Obliterators cannot ride in a Chaos Rhino or Chaos Land Raider.

### Chaos Predator (Codex Chaos Space Marines 4th ed.) (p. 100)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 70 | 13 | 11 | 10 | 4 | tank |

Equipment: autocannon, smoke launchers, searchlight.

Options:
- Upgrade the turret autocannon to a twin-linked lascannon. (+35 pts)
- Side sponsons (a pair)
- add dozer blade (+5 pts)
- add extra armour (+15 pts)
- add daemonic possession (+20 pts)
- add dirge caster (+5 pts)
- One pintle-mounted weapon

- The autocannon is turret-mounted.

### Chaos Vindicator (p. 101)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 125 | 13 | 11 | 10 | 4 | tank |

Equipment: demolisher cannon, smoke launchers, searchlight, dozer blade.

Options:
- add extra armour (+15 pts)
- add daemonic possession (+20 pts)
- add dirge caster (+5 pts)
- One pintle-mounted weapon

- The Demolisher cannon is hull-mounted; the dozer blade is standard.

### Chaos Defiler (Codex Chaos Space Marines 4th ed.) (p. 101)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 150 | 12 | 12 | 10 | 3 | 3 | 6 | 3 | 3 | walker |

Equipment: dreadnought close combat weapon, dreadnought close combat weapon, battle cannon, reaper autocannon, twin linked heavy flamer, daemonic possession, smoke launchers, searchlight.

Options:
- one of: defiler close combat arm; havoc launcher +5
- one of: twin linked heavy bolter; defiler close combat arm; twin linked lascannon +20

- It has two Dreadnought close combat weapons; the extra Attack for the pair is already in A 3.
- Daemonic Possession is standard: it ignores Crew Shaken and Crew Stunned, and its BS of 3 already reflects the upgrade.
- With both guns swapped for close combat arms it has 5 Attacks.
- The option line says 'the heavy flamer' for what the wargear list calls a twin-linked heavy flamer.
- It has no access to the other vehicle upgrades.

### Chaos Land Raider (Codex Chaos Space Marines 4th ed.) (p. 101)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 220 | 14 | 14 | 14 | 4 | tank |

Transport: 10; Fire points: 0; Access points: 3: front access ramp and a hatch on each side of the hull.

Equipment: twin linked lascannon, twin linked lascannon, twin linked heavy bolter, smoke launchers, searchlight.

Options:
- add dozer blade (+5 pts)
- add extra armour (+15 pts)
- add daemonic possession (+20 pts)
- add dirge caster (+5 pts)
- One pintle-mounted weapon

**Assault Vehicle.** Models that disembark from a Chaos Land Raider may assault in the same turn.

- Two sponson-mounted twin-linked lascannons and one hull-mounted twin-linked heavy bolter.
- Carries ten models; a model in Terminator armour counts as two. Obliterators and Summoned Daemons cannot be carried.
- Also the dedicated transport of a Chaos Terminator squad (p. 94); bought that way it uses no Heavy Support choice.
- No fire points: the top hatches are for the crew.

## Transport

### Chaos Rhino (Codex Chaos Space Marines 4th ed.) (p. 96)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 35 | 11 | 11 | 10 | 4 | tank |

Transport: 10; Fire points: 1; Access points: 3: two side hatches and a rear ramp.

Equipment: twin linked bolter, smoke launchers, searchlight.

Options:
- add dozer blade (+5 pts)
- add extra armour (+15 pts)
- add daemonic possession (+20 pts)
- One pintle-mounted weapon

**Repair.** An immobilised Chaos Rhino may attempt a repair in its Shooting phase instead of shooting. On a D6 roll of 6 the immobilised result is repaired and it may move again in later turns.

- Carries up to ten models. Models in Terminator armour, Obliterators and Summoned Daemons cannot be carried.
- One fire point: the top hatch; using it does not make the Rhino open-topped.
- Khorne Berzerkers may take one only if the squad is ten models or fewer.
- No Dirge Caster option is printed for the Rhino.

## Armoury

**Character wargear:** Jump pack / Wings 20; Wings 20; Bike 30; Daemonic Steed 30; Melta bombs 5; Personal Icon 5; Familiar 5; Plasma pistol 15; Terminator armour set {'chaos-lord': 30, 'chaos-sorcerer': 15}.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Autocannon | 48" | 7 | 4 | Heavy 2 |
| Blastmaster (Varied Frequency) | 36" | 5 | 4 | Assault 2, Pinning |
| Blastmaster (Single Frequency) | 48" | 8 | 3 | Heavy 1, Blast, Pinning |
| Boltgun | 24" | 4 | 5 | Rapid Fire |
| Bolt pistol | 12" | 4 | 5 | Pistol |
| Doom siren | Template | 5 | 3 | Assault 1, Template |
| Flamer | Template | 4 | 5 | Assault 1, Template |
| Heavy bolter | 36" | 5 | 4 | Heavy 3 |
| Heavy flamer | Template | 5 | 4 | Assault 1, Template |
| Lascannon | 48" | 9 | 2 | Heavy 1 |
| Meltagun | 12" | 8 | 1 | Assault 1, Melta |
| Missile launcher (Frag) | 48" | 4 | 6 | Heavy 1, Blast |
| Missile launcher (Krak) | 48" | 8 | 3 | Heavy 1 |
| Multi-melta | 24" | 8 | 1 | Heavy 1, Melta |
| Plasma cannon | 36" | 7 | 2 | Heavy 1, Blast, Gets hot |
| Plasma gun | 24" | 7 | 2 | Rapid Fire, Gets hot |
| Plasma pistol | 12" | 7 | 2 | Pistol, Gets hot |
| Reaper autocannon | 36" | 7 | 4 | Heavy 2, Twin linked |
| Sonic blaster (Assault) | 24" | 4 | 5 | Assault 2 |
| Sonic blaster (Heavy) | 24" | 4 | 5 | Heavy 3 |
| Havoc launcher | 48" | 5 | 5 | Heavy 1, Blast, Twin linked |
| Combi-weapon | 24" | 4 | 5 | Rapid Fire |
| Xyclos Needler | 18" | n/a | 6 | Assault 3 |
| Deathscreamer (Daemon Weapon of Tzeentch) | 24" | 4 | 3 | Assault D6 |
| The Tyrant's Claw (built-in heavy flamer) | Template | 5 | 4 | Assault 1, Template |
| Doombolt (psychic power) | 18" | 4 | 3 | Assault 3 |
| Bolt of Change (psychic power) | 24" | 8 | 1 | Assault 1 |
| Boltgun with Inferno Bolts | 24" | 4 | 3 | Rapid Fire |
| Bolt pistol with Inferno Bolts | 12" | 4 | 3 | Pistol |
| Battle cannon | 72" | 8 | 3 | Ordnance 1, Large blast |
| Demolisher cannon | 24" | 10 | 2 | Ordnance 1, Large blast |

## Wargear

- **Personal Icon** (p. 81): A teleport and summoning beacon with no other effect: Terminator-armoured models and Obliterators Deep Striking within 6" do not scatter, and Lesser Daemons may arrive within 6".
- **Icon of Chaos Glory** (p. 81): Beacon as a Personal Icon. The unit may also re-roll failed Morale checks. Lost if the bearer is killed.
- **Icon of Khorne** (p. 81): Beacon as a Personal Icon. Every model in the unit, except independent characters who have joined it, has the Mark of Khorne (+1 Attack). Lost if the bearer is killed.
- **Icon of Nurgle** (p. 81): Beacon as a Personal Icon. Every model in the unit, except independent characters who have joined it, has the Mark of Nurgle (+1 Toughness). Lost if the bearer is killed.
- **Icon of Slaanesh** (p. 81): Beacon as a Personal Icon. Every model in the unit, except independent characters who have joined it, has the Mark of Slaanesh (+1 Initiative). Lost if the bearer is killed.
- **Icon of Tzeentch** (p. 81): Beacon as a Personal Icon. Every model in the unit, except independent characters who have joined it, has the Mark of Tzeentch (5+ invulnerable save, or +1 to one it already has). Lost if the bearer is killed.
- **Combi-weapon** (p. 83): A bolter with a built-in meltagun, plasma gun or flamer. The bolter may fire every turn; the second weapon fires once per battle, and never in the same turn as the bolter.
- **Daemon Weapon** (p. 84): Chaos Lords only. Full rules and the five versions (no Mark, Bloodfeeder, Plaguebringer, Deathscreamer, Blissgiver) are on p. 93.
- **Chainfist** (p. 84): Terminator armour only. Exactly a power fist, but it rolls Strength + 2D6 for armour penetration instead of + D6.
- **Lightning claw** (p. 84): Ignores armour saves and re-rolls failed rolls to wound. A single claw gives no bonus Attack for a second weapon; only a pair does.
- **Force weapon** (p. 84): As in the rulebook: a power weapon with which the psyker may slay a wounded enemy outright by passing a Psychic test.
- **Blight grenades** (p. 38): Plague Marines (and Typhus). Enemy units that assault the bearers' unit do not gain the bonus Attacks for charging.
- **Chaos Space Marine bike** (p. 85): The rider follows the rulebook's Bike rules. Each bike is fitted with a twin-linked bolter.
- **Familiar** (p. 85): A Sorcerer with a Familiar may be given one psychic power more than normal. It is not a separate model and is removed only when its master dies.
- **Frag grenades** (p. 85): As in the rulebook.
- **Krak grenades** (p. 85): As in the rulebook.
- **Meltabombs** (p. 85): As in the rulebook.
- **Jump pack** (p. 85): The model is Jump Infantry, and may be held in Reserve and arrive by Deep Strike.
- **Wings** (p. 85): The model moves as Jump Infantry, and may be held in Reserve and arrive by Deep Strike.
- **Power armour** (p. 86): 3+ armour save.
- **Terminator armour** (p. 86): 2+ armour save and a 5+ invulnerable save. The wearer may move and fire heavy weapons and may assault after firing rapid fire or heavy weapons, but never makes a Sweeping Advance.
- **Daemonic Steed** (p. 86): Chaos Lord or Sorcerer with a Mark, 30 points: the steed of that Mark's god. All give +1 Attack.
- **Mount of Slaanesh** (p. 86): +1 Attack; the rider becomes Cavalry instead of Infantry.
- **Disc of Tzeentch** (p. 86): +1 Attack; the rider becomes Jump Infantry instead of Infantry.
- **Juggernaut of Khorne** (p. 86): +1 Attack and +1 Strength. The rider cannot be carried in transports, as if he were Cavalry.
- **Palanquin of Nurgle** (p. 86): +1 Attack and +1 Wound. The rider cannot ride in a Chaos Rhino and counts as two models in a Chaos Land Raider.
- **Daemonic Possession** (p. 87): The vehicle ignores Crew Shaken and Crew Stunned results entirely (passengers are still affected as normal), but its BS drops to 3.
- **Dirge Caster** (p. 87): When the vehicle Tank Shocks, the enemy takes a further -1 to its Leadership.
- **Dozer blade** (p. 87): The vehicle may re-roll a failed Difficult Terrain test, provided it will move no more than 6" that turn.
- **Extra armour** (p. 87): Crew Stunned results count as Crew Shaken instead.
- **Pintle-mounted combi-weapon** (p. 87): An extra weapon with the combi-weapon rules; it may always be fired on top of the vehicle's other weapons if the vehicle moved no more than 6".
- **Pintle-mounted twin-linked bolter** (p. 87): An extra twin-linked bolter; it may always be fired on top of the vehicle's other weapons if the vehicle moved no more than 6".
- **Searchlight** (p. 87): For Night Fighting. The vehicle still rolls to pick its target, but once it has fired at a unit that unit is lit up: other units firing at it this Shooting phase ignore Night Fighting. In the next enemy turn the vehicle itself can be targeted without the Night Fighting roll.
- **Smoke launchers** (p. 87): As in the rulebook.
- **Havoc launcher** (p. 87): Pintle weapon option for vehicles (15 points) and a Defiler option (5 points). Profile in weapons.yaml (id havoc-launcher).
- **Obliterator weapons** (p. 35): One weapon per Shooting phase, the same for the whole squad: lascannon, multi-melta, plasma cannon, twin-linked plasma gun, twin-linked meltagun or twin-linked flamer.
- **Inferno Bolts** (p. 37): Thousand Sons bolters, the Aspiring Sorcerer's bolt pistol and Ahriman's bolt pistol are AP 3.
- **Defiler close combat arm** (p. 101): Replaces one of the Defiler's guns at no cost and adds +1 Attack.
- **Daemon Sword Drach'nyen** (p. 46): With the Talon of Horus it counts as one Daemon Weapon that doubles Abaddon's Strength; see the rule.
- **Talon of Horus** (p. 46): With Drach'nyen it lets Abaddon re-roll every failed roll to wound in close combat; see the rule.
- **The Chirurgeon** (p. 53): Gives Fabius two extra Attacks and +1 Strength (both already in his profile) and the Feel No Pain rule.
- **Rod of Torment** (p. 53): A close combat weapon. Any enemy model that suffers one or more wounds from it suffers Instant Death, whatever its Toughness.
- **The Tyrant's Claw** (p. 57): A power fist with a built-in heavy flamer.
- **Manreaper** (p. 55): A Daemon Weapon that is also a force weapon; see the rule.
- **Gorechild** (p. 48): Khârn always hits on 2+ in close combat; a power weapon that adds an extra D6 to armour penetration against vehicles.
- **The Black Staff of Ahriman** (p. 51): A force weapon that allows up to three Psychic tests a turn; see the rule.
- **Lash of Torment** (p. 54): A close combat weapon; models in base contact with Lucius lose 1 Attack (minimum 1).
- **Armour of Shrieking Souls** (p. 54): Power armour. Each armour or invulnerable save Lucius passes in close combat deals a Strength 4 hit, ignoring armour saves, to the unit that caused the wound.

## Psychic powers

- A psyker may attempt one psychic power per turn. With the Mark of Tzeentch he may attempt two per player turn, but not two that both count as firing a weapon.
- Sorcerer: must buy one power; one more with the Mark of Tzeentch; one more with a Familiar (pp. 85, 93).
- Daemon Prince: may buy one power (two with the Mark of Tzeentch); none with the Mark of Khorne (p. 92).
- Aspiring Sorcerer of the Thousand Sons: must buy exactly one of Doombolt, Warptime, Wind of Chaos, Gift of Chaos or Bolt of Change, at the same prices (p. 98).
- Every power needs a successful Psychic test as in the rulebook. The prices are the same for every model that may buy a power.
- Fixed powers: Ahriman has Doombolt, Warptime, Wind of Chaos, Gift of Chaos and Bolt of Change; Typhus has Wind of Chaos and Nurgle's Rot; Huron Blackheart has Warptime.

- **Doombolt** (+10 pts): Used instead of firing another ranged weapon. It is a shooting attack that rolls to hit and to wound as normal.
- **Warptime** (+25 pts): If the test is passed, the psyker may re-roll all his rolls to hit and to wound until the end of that player's turn.
- **Wind of Chaos** (+30 pts): Used instead of firing another ranged weapon and placed like a template weapon. Every model wholly or partly under the template takes a wound on a D6 roll of 4+, with no armour or cover save.
- **Gift of Chaos** (+30 pts): Pick an enemy model, then take the Psychic test; psyker and target may be in close combat. If it passes and the target is within 6", roll a D6 - if the roll is higher than the target's Toughness it is removed as a casualty with no save of any kind.
- **Nurgle's Rot** (+15 pts): Used instead of firing another ranged weapon; psyker and targets may be in close combat. Every enemy model within 6" of the psyker takes a Strength 3 hit with AP -.
- **Bolt of Change** (+25 pts): Used instead of firing another ranged weapon. It is a shooting attack that rolls to hit and to wound as normal.
- **Lash of Submission** (+20 pts): Used instead of firing another ranged weapon. Pick a non-vehicle enemy unit that the psyker can see within 24"; if the test is passed the Chaos player moves that unit 2D6" and it must then take a Pinning test.

