# Dark Eldar: Codex Dark Eldar 1st printing

A period army list for play under the 4th edition rules. Source: codex-dark-eldar. Strategy Rating 2. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Fleet of Foot** (p. 5). As the Fleet universal special rule - a unit that does not shoot may instead run D6" in the Shooting phase, ignoring difficult terrain and other movement penalties - but the codex bars a list of models from running.
- May not run: Dark Eldar vehicles and jetbikes.
- May not run: any model with a save better than 4+ (the book's example is Incubi).
- May not run: the Talos, Grotesques, Hellions and Scourges.
- A model with a shadow field may still run despite its 2+ invulnerable save (p. 15).
- Mandrakes may not run while they are still hidden (p. 8).
- A Retinue that mixes Warriors and Incubi is held back by coherency, because the Incubi cannot run.

**Piratical Raiders** (p. 5). In any mission that has an attacker and a defender, the Dark Eldar are always the attackers.

**Capturing Prisoners** (p. 5). Enemy models lost in an assault the Dark Eldar win can be taken prisoner, and each prisoner is worth 1 victory point at the end of the mission.
- When the Dark Eldar win a close combat and the enemy falls back, roll a D6 for each enemy casualty of that assault; on 4+ the model is a prisoner.
- When the Dark Eldar catch and destroy the fleeing enemy by out-rolling them in the pursuit, every model removed that way is a prisoner.
- Put prisoners to one side to count them. They have no effect in missions that do not use victory points.
- Per the Q&A, Necrons cannot be captured for victory points.

**Squad weapon upgrades** (p. 5). Where a squad may give some models upgraded weapons (shredders, blasters, heavy weapons), only ordinary squad members may take them, never the squad's character.

**One Archon or one Archite** (p. 96). An army may never hold more than one Archon, or one Wych Archite. Dracons and Wych Dracites are limited only by the HQ choices the mission allows.
- A special character who counts as the army's Archon (Asdrubael Vect, Kruellagh) or Archite (Lelith) uses up this allowance.
- Chapter Approved 2003 correction (p. 96, reprinted 2004). The codex as printed sets no limit on Archons.

**Wych Cult** (p. 97). An army led by a Wych Lord is a Wych Cult army and changes the list.
- Wych squads are Troops choices instead of Elites.
- Warrior squads and Raider squads are Elites choices instead of Troops.
- Haemonculi, Grotesques, Talos and Dark Eldar Lords may not be used.
- It may take as many Warp Beast packs as it has Wych squads; they use no Force Organisation slot.
- Chapter Approved 2003 correction (p. 97, reprinted 2004); not in the codex as printed. The builder does not apply the slot changes yet (see army_variants).

**Dodge** (p. 96-97). Wyches and Wych Lords have a 4+ invulnerable save while fighting in an assault. Against shooting they only have their 6+ armour save.
- Only Wych squad members and Wych Lords have it. A Wych Lord riding a Reaver jetbike or a Hellion skyboard does not.
- Chapter Approved 2003 correction (pp. 96-97, reprinted 2004); not in the codex as printed.

**Wych Weapons** (p. 96). One rule now covers every Wych gladiatorial weapon. A squad that pays for Wych weapons is treated as having them spread through the squad; which models actually show them does not matter, as long as a few do.
- No model fighting the Wyches in close combat counts the bonus attack for an additional close combat weapon.
- Enemies whose unmodified Strength is below 6 halve their Weapon Skill, rounding up, for attacks made against the Wyches. Enemies of Strength 6 or more are not affected.
- Models with Wych weapons still count as carrying a splinter pistol and close combat weapon for their own attacks, or the shredder or blaster they took.
- A Wych Lord always has Wych weapons, at no cost (p. 97).
- Per the Q&A, enemies who hit on a fixed roll whatever the Weapon Skills are not affected, and only the models actually attacking the Wyches are halved.
- Chapter Approved 2003 correction (p. 96, reprinted 2004): the effects on codex p. 9 are no longer used. The codex as printed has three free combinations with their own rules (see wargear.yaml, wych_weapons).

**Combat Drugs (squads)** (p. 9, 11). Wyches, Reaver jetbike squads and Hellions roll a D6 for each squad at the start of the battle; the result applies to that squad for the whole game.
- Roll separately for every squad.
- A squad's Succubus who carries her own combat drug dispenser (Armoury, 25 points) uses only the dispenser's effects; the squad result does not apply to her.
- The Beastmaster of a Warp Beast pack does not roll - he always has the 12" assault result.
- Per the Q&A, the 12" assault through difficult terrain rolls two dice and doubles the highest.

**Dark Eldar wargear and the rulebook** (p. 14). Where a codex wargear entry differs from the rulebook, the codex entry is used; anything the codex does not describe works exactly as the rulebook says.

**Special characters** (p. 33, 40-41). Drazhar, Urien Rakarth and Decapitator may only be fielded when both players agree to special characters, exactly as written and with no extra equipment. See units-special-characters.yaml.
- The contents list also names Asdrubael Vect, Kruellagh the Vile and Lelith Hesperax; their pages (printed pp. 36-39) are missing from the scan.

## HQ

### Dark Eldar Lord (Codex Dark Eldar 1st printing) (p. 7)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Archon | 60 | 6 | 6 | 3 | 3 | 3 | 7 | 3 | 9 | 5+ |
| Dracon | 35 | 5 | 5 | 3 | 3 | 2 | 6 | 2 | 9 | 5+ |

Options:
- Whole squad: may take items from the Armoury
- may lead a dark eldar retinue

**Lord and Retinue.** A Lord on his own is an independent character. With a Retinue of Warriors and/or Incubi he is not - he and the Retinue are a single unit for the whole battle, and the Retinue uses no HQ slot of its own.

- One Archon at most in the army, and none if the army has a Wych Archite; Dracons are limited only by the HQ slots. Chapter Approved 2003 correction (p. 96, reprinted 2004); the codex as printed sets no limit.
- Not available to an army led by a Wych Lord (Wych Cult, Chapter Approved 2003 p. 97).
- The Raider (+55 points) is bought through the Retinue entry and needs the Lord and Retinue together to number ten models or fewer. A lone Lord has no transport option in this printing.
- Per the Q&A a Lord may ride a Hellion skyboard, but he and his Retinue must all be aboard the Raider or all off it.

### Haemonculus (Codex Dark Eldar 1st printing) (p. 7)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Haemonculus | 25 | 4 | 4 | 3 | 4 | 2 | 4 | 2 | 8 | 5+ |

Squad: 1-3 Haemonculi as a single HQ choice.

Options:
- Any model: Wargear as normal; from the weapon lists only the 'Haemonculi only' weapons.

- One HQ choice buys one, two or three Haemonculi. Each is a separate independent character.
- The entry restricts them to 'Haemonculi only' weapons: destructor (15), scissorhand (5), stinger (5).
- Not available to an army led by a Wych Lord (Wych Cult, Chapter Approved 2003 p. 97).

### Dark Eldar Retinue (Codex Dark Eldar 1st printing) (p. 7)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warrior | 8 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 8 | 5+ |
| Incubi | 25 | 5 | 4 | 3 | 3 | 1 | 5 | 1 | 8 | 3+ |
| Incubi Master | 18 | 5 | 4 | 3 | 3 | 1 | 6 | 2 | 9 | 3+ |

Bought with a Dark Eldar Lord; forms one unit with him and does not use an HQ slot.

Squad: 5-10 Dark Eldar, any mix of Warriors and Incubi.

Options:
- Up to 2 models: one of: splinter cannon +10; dark lance +15
- Up to 2 models: one of: shredder +10; blaster +6
- Whole squad: add plasma grenades (+2 pts per model)
- Up to 1 model: becomes Incubi Master (+18 pts). requires profile count min {'Incubi': 5}

Transport: raider (squad of 10 or fewer).

- The Incubi Master upgrade needs five or more Incubi in the Retinue. He keeps the tormentor helm and punisher and may add wargear from the Armoury.
- Incubi pay 6 points for a blaster here; every other squad pays 5 or 10. Printed that way on p. 7.
- Chapter Approved 2003 correction (p. 96, reprinted 2004): the Retinue may be given plasma grenades at +2 points per model, all or none. The codex as printed has no grenade option.
- A Wych Lord may not take this Retinue (Chapter Approved 2003 p. 97).
- Incubi have a 3+ save and may not use Fleet of Foot, so only an all-Warrior Retinue can run freely.
- This printing has no separate Incubi squad; Incubi appear only in the Retinue.
- Drazhar (special character) may take the place of one Incubi.

### Dark Eldar Wych Lord (Codex Dark Eldar 1st printing) (p. 97)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wych Archite | 70 | 6 | 6 | 3 | 3 | 3 | 8 | 3 | 9 | 6+ |
| Wych Dracite | 45 | 5 | 5 | 3 | 3 | 2 | 7 | 2 | 9 | 6+ |

Equipment: wych weapons.

Options:
- Whole squad: may take items from the Armoury
- may lead a wych retinue

**Wych Lord and Wych Retinue.** A Wych Lord on his own is an independent character. He may instead be accompanied by a Retinue of 5 to 10 Wyches, picked from the Wyches entry with that entry's options for characters, special weapons and transports, and Wych weapons. He may never take the Dark Eldar Retinue of Warriors and Incubi (p. 7).

- New HQ entry from the Chapter Approved 2003 update (p. 97, reprinted 2004); a Wych Lord may take the place of the Dark Eldar Lord as an HQ choice. Not in the codex as printed.
- Dodge: 4+ invulnerable save in close combat, lost while riding a Reaver jetbike or Hellion skyboard. Against shooting the save is the 6+ armour save.
- Taking a Wych Lord makes the army a Wych Cult army (de.wych-cult).
- One Wych Archite at most in the army, and none if the army has an Archon; Wych Dracites are limited only by the HQ slots.
- The entry gives the Wych Lord no combat drugs of his own; a dispenser may be bought from the Armoury (25 points).

### Wych Retinue (Codex Dark Eldar 1st printing) (p. 97)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wych | 12 | 4 | 4 | 3 | 3 | 1 | 6 | 1 | 8 | 6+ |
| Wych Succubus | 8 | 4 | 4 | 3 | 3 | 1 | 6 | 2 | 8 | 6+ |

Bought with a Wych Lord; forms one unit with him.

Squad: 5-10 Wyches.

Equipment: splinter pistol, close combat weapon.

Options:
- Up to 2 models: one of: shredder +10; blaster +5
- Whole squad: add wych weapons (+1 pts per model)
- Up to 1 model: becomes Wych Succubus (+8 pts)

Transport: raider (squad of 10 or fewer).

- New with the Wych Lord (Chapter Approved 2003 p. 97, reprinted 2004): 5-10 Wyches chosen from the Wyches entry (p. 9, as updated), with its character, special weapon and transport options, and Wych weapons. Recorded as its own unit so the builder can attach it to a Wych Lord.
- The Wyches entry allows a Raider for a squad of ten or fewer. A Raider carries ten, so the Lord and Retinue together must number ten or fewer to ride one; the update does not spell that out.
- Rolls for combat drugs and has the Dodge save like any Wych squad, as Wyches taken from the Wyches entry.
- Lelith Hesperax's own Retinue (p. 39, second printing) is described separately: up to 10 Wyches with all the Wych squad's options, and the player picks their combat drug result. It is not this entry.

### Drazhar (Codex Dark Eldar 1st printing) (p. 40)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Drazhar | 90 | 6 | 4 | 4 | 3 | 3 | 6 | 2(3) | 9 | 3+ |

Joins a Dark Eldar Lord's Retinue in place of one of its Incubi; uses no slot of his own.

Equipment: tormentor helm, disemboweller blades.

**Disemboweller Blades.** A pair of power weapons that cause two wounds per hit - make two rolls to wound for every hit. The bonus Attack for the second blade is already in his profile (the bracketed 3).

**Bodyguard.** In the Assault phase of either player's turn Drazhar may swap places with the Lord whose Retinue he belongs to. The swap happens after charge moves and before any close combat is fought.

- Any Dark Eldar Retinue may include him; he counts as one of the Incubi allowed.
- His 3+ save bars him from Fleet of Foot.
- The entry does not call him an independent character; he is a member of the Retinue.

### Urien Rakarth (Codex Dark Eldar 1st printing) (p. 40)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Urien | 100 | 4 | 4 | 3 | 4 | 2 | 4 | 2 | 8 | 5+ |

Equipment: destructor, stinger, poisoned blades, crucible of malediction.

Options:
- may lead a uber grotesques

**Master Haemonculus.** Urien's weapons wound automatically whenever they hit; no roll to wound is made. Armour saves are taken as normal.

**Retinue of Uber Grotesques.** Urien may take up to five Uber Grotesques as a Retinue. They are picked like an ordinary Grotesque unit and cost the same per model, use no Elites slot, have a better profile and otherwise follow all the Grotesque rules.
- Urien is an independent character only while he has no Retinue.

- Counts as one of the army's HQ choices.
- His Crucible of Malediction is the army's one crucible.

### Uber Grotesques (Codex Dark Eldar 1st printing) (p. 40)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Uber Grotesque | 15 | 5 | 0 | 4 | 3 | 2 | 4 | 2 | 6 | 5+ |

Urien Rakarth's Retinue; part of his HQ choice and does not use an Elites slot.

Squad: Up to five Uber Grotesques.

Transport: raider.

- The points column prints '+15'; the text says they cost the same as ordinary Grotesques (15 points each).
- Unlike ordinary Grotesques the profile prints a 5+ save.
- Follows the Grotesque rules, including the Raider option when accompanied by an independent character, and may not use Fleet of Foot.

### Decapitator (Codex Dark Eldar 1st printing) (p. 41)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Decapitator | 112 | 5(6) | 5 | 3 | 3 | 2 | 6 | 2(4) | 9 | 5+ |

Equipment: gruesome talisman, trophy rack, splinter pistol, decapitator blade.

**Additional Limbs.** Two grafted arms give +2 Attacks and +1 Weapon Skill. Both are already in the profile (the bracketed 6 and 4).

**Decapitator (weapon).** A power weapon. Any of his to-hit rolls that comes up 6 is resolved at double Strength.

**Master Infiltrator.** Decapitator is never deployed normally, even in missions without Infiltrate. The player secretly writes down where he is hiding, which must be outside both deployment zones, and reveals him at any time by showing the note.
- He must be revealed in the Dark Eldar player's third turn at the latest.

- Counts as one of the army's HQ choices.
- An independent character who will never join another unit.
- His 'severed heads' count as a trophy rack; recorded as trophy-rack.
- Shadow-skinned works exactly as for Mandrakes.

### Asdrubael Vect (Codex Dark Eldar 1st printing) (p. 36-37)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 277 | 14/11 | 14/11 | 14/10 | 6 | 6 | 4 | 7 | 5 | fast, skimmer, open-topped |

Equipment: dais of destruction.

**Dais of Destruction.** A heavily modified Ravager. Vect, the Dais and his bodyguard are one model with one profile; enemies cannot pick out parts of it, and Vect and his bodyguard cannot dismount. Fast, skimmer, open-topped.

**Energy Field.** Armour 14 on every facing against shooting. Close combat attacks are made against the Dais' own armour, 11 front and sides and 10 rear.

**Firepower.** Two disintegrators and a dark lance. Vect and his two bodyguards also fire splinter pistols, as passengers on an open-topped skimmer do. Everything fires at BS 6.

**Close Combat.** If the Dais moved 12 inches or less it may assault up to 6 inches when within 6 inches of an enemy. It fights like a Dreadnought with the profile's WS, S, I and Attacks, which already include the bonus for two weapons. The attacks are power weapon attacks, so no armour saves. As a vehicle it never falls back, even if it loses the combat.

- Only for an army of the Kabal of the Black Heart of 2,000 points or more. He is the army's Archon and takes one HQ choice.
- Used exactly as described; no extra equipment from the Armoury.
- Independent character who never joins another unit.

### Kruellagh the Vile (Codex Dark Eldar 1st printing) (p. 38)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Kruellagh | 125 | 6 | 6 | 3 | 3 | 3 | 7 | 3(4) | 9 | 5+ |

Equipment: hell mask, terrorfex, soul flayer.

**Soul Flayer.** Counts as two sets of poisoned blades - +1 Attack (already in the bracketed profile value) and always wounds on 2+. Each living model she kills in close combat while in base contact adds +1 to her Attacks during the next player's turn only.

**Damnation Grenades.** Her terrorfex may fire normally or fire a Damnation grenade.

- Only for an army of the Kabal of the Flayed Skull of 1,500 points or more. She is the army's Archon and takes one HQ choice.
- Used exactly as described; no extra equipment from the Armoury.
- Independent character unless accompanied by a Retinue.

### Lelith Hesperax (Codex Dark Eldar 1st printing) (p. 39)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Lelith | 90 | 7 | 6 | 3 | 3 | 3 | 8 | 3 | 9 | 6+ |

Equipment: agoniser, splinter pistol, shadow field, wych weapons.

**Wych Weapons (Lelith).** Nobody in a unit fighting Lelith counts as having an additional close combat weapon. Enemies with an unmodified Strength below 6 halve their WS, rounding up, for attacks made against her.

**Wych Army.** Lelith may only lead a Wych army, chosen from the Dark Eldar list with these changes.
- Wych squads are Troops instead of Elites.
- Warrior and Raider squads are Elites instead of Troops.
- No Archons, Archites, Haemonculi, Grotesques or Talos.
- A normal Dark Eldar army can only field her as an ally, using the rules for a joint force (her and a small Wych contingent).

- Chapter Approved 2003 correction (p. 97, reprinted 2004): 90 points, armed with an agoniser, a splinter pistol and Wych weapons. The update says the codex as printed had her at 110 points; that page is missing from the 1998 scan, and this entry, taken from the second printing, already has the corrected points and weapons. The update does not mention her shadow field, which the second printing keeps.
- Only for a Wych army of 1,500 points or more. She is the army's Archite and takes one HQ choice.
- Used exactly as described; no extra equipment.
- Independent character unless accompanied by a Retinue.

## Elites

### Grotesques (Codex Dark Eldar 1st printing) (p. 8)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Grotesque | 15 | 4 | 0 | 4 | 3 | 2 | 3 | 2 | 5 | - |

Squad: 3-10 Grotesques.

Transport: raider.

**Stupid.** Unless an independent character is with them, Grotesques must pass a Leadership test in order to move in the Movement phase. No test is needed to make an assault move.

**Feel No Pain (codex wording).** As printed, Grotesques ignore every shooting hit whose Strength is less than twice their Toughness, so only Strength 6 or more affects them - and a ranged hit that does affect them kills outright. Close combat hits work normally.
- This is not the 4th edition Feel No Pain (a 4+ roll to ignore each wound, none against instant death or armour-ignoring close combat attacks). Under the project convention the rulebook version, usr.feel-no-pain, is the definitive one.
- Per the Q&A, damage that is rolled as a fixed 4+ rather than by Strength (for example a crashing Raider) costs a Grotesque one wound.

**Terrifying Opponent.** An enemy beaten by Grotesques in close combat falls back automatically, with no Morale check.

- May not use Fleet of Foot.
- A Raider (+55 points) is only available when an independent character, bought as a separate HQ choice, accompanies the squad; he must be with them for them to embark or disembark.
- Not available to an army led by a Wych Lord (Wych Cult, Chapter Approved 2003 p. 97).

### Mandrakes (Codex Dark Eldar 1st printing) (p. 8)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Mandrake | 15 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 8 | 5+ |

Squad: 5-10 Mandrakes.

Equipment: splinter pistol, close combat weapon.

**Shadow-skinned.** Mandrakes always count as being in cover, even in the open, which gives them a 5+ save against most attacks. In an assault they count as in cover too, so they strike first unless the attackers have frag grenades. Against attacks that ignore cover they use their ordinary 5+ armour save.
- When they really are in cover they add +2 to that cover's normal save, so 3+ in woods, rubble and the like; in the open it stays 5+ (Chapter Approved 2003 correction, p. 96).

**Hidden Deployment.** Mandrakes always start on the table, even when the mission would put them in reserve. Instead of the squad, place three Mandrake models (whatever the squad's size) separately, anywhere the mission's deployment rules allow; one of them marks where the squad really is, and the player need not decide which until it is revealed.
- Until revealed, the enemy cannot shoot, assault or otherwise attack the markers, and the markers do not affect the enemy - no crossfire, no blocking line of sight.
- A hidden marker may only move up to 6" in the Movement phase. It does nothing else and may not use Fleet of Foot.
- The squad may be revealed at the start of any phase of the Dark Eldar player's own turn, and must be revealed by the end of the third turn.
- To reveal, pick one marker, remove the other two and place the rest of the squad within 4" of the one chosen. From then on the squad follows the normal rules and cannot hide again.

- Chapter Approved 2003 correction (p. 96, reprinted 2004): +2 to their cover save when actually in cover (3+ in woods, rubble and the like), 5+ in the open as before. The codex as printed has no bonus for being in real cover.
- No character upgrade, no options and no Raider.

### Wyches (Codex Dark Eldar 1st printing) (p. 9)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Wych | 12 | 4 | 4 | 3 | 3 | 1 | 6 | 1 | 8 | 6+ |
| Wych Succubus | 8 | 4 | 4 | 3 | 3 | 1 | 6 | 2 | 8 | 6+ |

Squad: 5-20 Wyches.

Equipment: splinter pistol, close combat weapon.

Options:
- Up to 2 models: one of: shredder +10; blaster +5
- Whole squad: add plasma grenades (+2 pts per model)
- Whole squad: add haywire grenades (+4 pts per model)
- Whole squad: add wych weapons (+1 pts per model)
- Up to 1 model: becomes Wych Succubus (+8 pts)

Transport: raider (squad of 10 or fewer).

- Chapter Approved 2003 correction (p. 96, reprinted 2004): 12 points per Wych (the Succubus stays +8), a 4+ invulnerable save while fighting in an assault (6+ against shooting), and Wych weapons for the whole squad at +1 point per model. The codex as printed has 10 points per Wych, no invulnerable save, and three free Wych weapon combinations (shardnet and impaler, hydraknives, razorsnare and falchion), each for one ordinary Wych, which the Succubus could also take in place of her pistol and close combat weapon.
- Models with Wych weapons still count as carrying a splinter pistol and close combat weapon, or their shredder or blaster (de.wych-weapons).
- The Succubus has a splinter pistol and close combat weapon and may add equipment from the Armoury.
- Plasma grenades stay +2 points per model here: the update does not change them (the second printing charges +1).
- Having any Wych squad in the army unlocks one Warp Beast pack; a Wych Lord's army gets one pack per Wych squad.
- Troops in an army led by a Wych Lord (Wych Cult, Chapter Approved 2003 p. 97); the builder still lists them as Elites. A Wych Lord's Retinue is 5-10 of these Wyches; see wych-retinue in units-hq.yaml.

### Warp Beast Pack (Codex Dark Eldar 1st printing) (0-1) (p. 9)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warp Beast | 12 | 4 | 0 | 4 | 3 | 1 | 5 | 3 | 3 | 6+ |
| Beastmaster | 15 | 4 | 4 | 3 | 3 | 1 | 6 | 1 | 8 | 6+ |

Does not use up an Elites choice. Available only if the army includes at least one squad of Wyches.

Squad: A Beastmaster and 3-5 Warp Beasts.

**Warp Beasts.** Warp Beasts have Fleet of Foot and charge up to 12" in the Assault phase like cavalry. They cross difficult terrain as infantry do, and when assaulting through it they move double the highest dice rolled.
- If the Beastmaster is dead and the pack is forced to fall back, the beasts vanish into the warp and are removed from play.

**Beastmaster.** The Beastmaster uses combat drugs as Wyches do, but does not roll - he always has the 12" assault move result, so he keeps up with his pack.
- If he is killed, in each Dark Eldar turn the pack moves toward the nearest unit, friend or foe, and assaults it if it can.

- The Beastmaster is priced as a model (15 points), not as an upgrade; a pack costs 15 plus 12 per Warp Beast.
- The Beastmaster is not offered Armoury access.
- Wych Cult: an army led by a Wych Lord may include as many packs as it has Wych squads, none using a Force Organisation slot (Chapter Approved 2003 correction, p. 97, reprinted 2004). The builder still applies 0-1.

## Troops

### Warrior Squad (Codex Dark Eldar 1st printing) (p. 10)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warrior | 8 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 8 | 5+ |
| Sybarite | 6 | 4 | 4 | 3 | 3 | 1 | 5 | 2 | 8 | 5+ |

Squad: 10-20 Dark Eldar Warriors.

Equipment: splinter rifle.

Options:
- Up to 2 models: one of: shredder +10; blaster +5
- Up to 2 models: one of: dark lance +10; splinter cannon +10
- Up to 1 model: becomes Sybarite (+6 pts)
- Sybarite: replace splinter rifle with splinter pistol, close combat weapon (free). requires option sybarite

- The two special weapons and the two heavy weapons are separate allowances, so a squad may have up to four upgraded models.
- This squad has no Raider option; Warriors who want one are bought as a Raider Squad.
- Elites in an army led by a Wych Lord (Wych Cult, Chapter Approved 2003 p. 97). The builder still lists it as Troops.

### Raider Squad (Codex Dark Eldar 1st printing) (p. 10)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Warrior | 8 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 8 | 5+ |
| Sybarite | 6 | 4 | 4 | 3 | 3 | 1 | 5 | 2 | 8 | 5+ |

Squad: 5-10 Dark Eldar Warriors mounted on a Raider.

Equipment: splinter rifle.

Options:
- Up to 1 model: one of: shredder +10; blaster +5
- Up to 1 model: one of: dark lance +10; splinter cannon +10
- Up to 1 model: becomes Sybarite (+6 pts)
- Sybarite: replace splinter rifle with splinter pistol, close combat weapon (free). requires option sybarite

Transport: raider.

- The Raider is compulsory - the squad must be bought with one at +55 points.
- Elites in an army led by a Wych Lord (Wych Cult, Chapter Approved 2003 p. 97). The builder still lists it as Troops.

## Fast Attack

### Reaver Jetbike Squad (Codex Dark Eldar 1st printing) (p. 11)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Reaver | 25 | 4 | 4 | 4 | 4 | 1 | 6 | 1 | 8 | 4+ |
| Reaver Succubus | 16 | 4 | 4 | 4 | 4 | 1 | 6 | 2 | 8 | 4+ |

Squad: 3-10 Reaver jetbikes.

Equipment: splinter pistol, reaver jetbike, splinter rifle.

Options:
- Up to 2 models: one of: shredder +15; blaster +10
- Up to 1 model: becomes Reaver Succubus (+16 pts)

- Chapter Approved 2003 correction (p. 96, reprinted 2004): 25 points per Reaver jetbike. The codex as printed has 30.
- The profile is printed with Strength 4 and Toughness 4, which already includes the jetbike. The Q&A confirms the jetbike gives +1 Toughness and should also be read as giving +1 Strength.
- Reaver jetbike rules, including the turbo-booster, are in wargear.yaml.
- May not use Fleet of Foot.
- A Succubus on a Reaver jetbike may carry single-handed weapons only and use one at a time.
- Combat drugs: roll on the Reavers and Hellions table (result 1 is Crazed).

### Hellions (Codex Dark Eldar 1st printing) (0-1) (p. 11)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Hellion | 18 | 4 | 4 | 3 | 3 | 1 | 6 | 1 | 8 | 5+ |
| Hellion Succubus | 16 | 4 | 4 | 3 | 3 | 1 | 6 | 2 | 8 | 5+ |

Squad: 3-10 Hellions.

Equipment: hellglaive, hellion skyboard.

Options:
- Up to 1 model: one of: shredder +15; blaster +10
- Up to 1 model: becomes Hellion Succubus (+16 pts)

**Deep Strike.** Riders of Hellion skyboards may arrive by Deep Strike when the scenario being played allows it. When it does not, they set up with the rest of the army.
- Chapter Approved 2003 correction (p. 97, reprinted 2004); not in the codex as printed.

**Breaking off combat.** At the end of a round of close combat in which neither the Hellions nor at least some of their opponents have to fall back, the Hellions may choose to break off. They fall back 3D6" in any direction and regroup automatically at the end of that move, even with enemies within 6" or below half strength. The enemy models they were fighting may only consolidate.
- The Crazed! combat drug result stops them breaking off; they must stay and fight.
- Chapter Approved 2003 correction (p. 97, reprinted 2004); not in the codex as printed. The second printing calls it Hit & Run; the update does not name it.
- The 4th edition universal rule Hit & Run (usr.hit-and-run) is the definitive one: 3D6" in a straight line in any direction, never into contact with an enemy, automatic, and the enemy may consolidate.

- Chapter Approved 2003 correction (p. 97, reprinted 2004): 18 points per Hellion (the Succubus stays +16), Deep Strike, breaking off combat, and the skyboard's 5+ invulnerable jink save. The codex as printed has 16 points per Hellion and none of these rules.
- The Weapons line lists only the hellglaive; the skyboard comes from the squad's special rules, which point to the wargear section.
- Skyboard and hellglaive rules are in wargear.yaml. May not use Fleet of Foot.
- Combat drugs: roll on the Reavers and Hellions table (result 1 is Crazed).
- The skyboard also gives a 5+ invulnerable save against shooting if the model moved in its previous turn, and the hellglaive keeps its +1 Strength on the charge even if it was fired that turn (wargear.yaml).

## Heavy Support

### Dark Eldar Scourges (Codex Dark Eldar 1st printing) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Scourge | 16 | 4 | 4 | 3 | 3 | 1 | 5 | 1 | 8 | 5+ |
| Sybarite | 6 | 4 | 4 | 3 | 3 | 1 | 5 | 2 | 8 | 5+ |

Squad: 5-10 Dark Eldar Scourges.

Equipment: splinter rifle.

Options:
- Up to 4 models: one of: splinter cannon +20; dark lance +25
- Up to 1 model: becomes Sybarite (+6 pts)
- Sybarite: replace splinter rifle with splinter pistol, close combat weapon (free). requires option sybarite

**Jump Packs.** Scourge wings work exactly as jump packs.

**Deep Strike.** Scourges may always be held in reserve and arrive by Deep Strike, even in missions that do not normally use Reserves or Deep Strike.

- May not use Fleet of Foot.
- Heavy weapons cost twice what Warriors pay (splinter cannon 20, dark lance 25).

### Ravager (Codex Dark Eldar 1st printing) (p. 12)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 105 | 11 | 11 | 10 | 4 | fast, skimmer, open-topped |

Crew: Dark Eldar Warriors.

Equipment: dark lance, dark lance, dark lance.

Options:
- weapons 3: Any of the three dark lances may become a disintegrator at +5 points each.
- may take items from the Armoury

- Chapter Approved 2003 correction (p. 99, reprinted 2004): vehicle upgrades at the Ravager price - horrorfex +5, night shield +20, screaming jets +10, scythes +10. A Ravager may not take scaling nets, slave snares, torture amp or trophy racks. The codex as printed has no vehicle upgrades.
- No transport capacity is listed.
- May not use Fleet of Foot.

### Talos (Codex Dark Eldar 1st printing) (p. 12)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Talos | 100 | 5 | 3 | 7 | 7 | 3 | 4 | D6 | - | 3+ |

Equipment: talos sting, talos claws.

**Wildfire.** The Talos does not pick a target for its sting. Roll its six shots to hit, then give the first hit to the nearest enemy model, the second to the next nearest, and so on until the hits run out. Models from several units can be hit.
- Only models in range and in line of sight can be hit, and each only once; hits left over are lost.
- Per the Q&A, the exact models hit are the ones removed, and 'model' includes vehicles.

**Talos Claws.** The Talos rolls a D6 for its Attacks each time it fights, +1 if it charged. It rolls to hit and to wound as normal and its attacks allow no armour save.
- Against a vehicle it makes one Armour Penetration roll only, adding +1 for every hit it scored after the first.

**Skimmer.** The Talos crosses difficult terrain with no penalty. If it starts or ends its move in difficult terrain it takes a wound, with no save, on a D6 roll of 1.

- The codex's Fearless (never falls back, cannot be pinned, passes every Morale check) matches the universal special rule.
- May not use Fleet of Foot.
- Per the Q&A, enemies do not need 6s to hit it in close combat for being a skimmer.
- Not available to an army led by a Wych Lord (Wych Cult, Chapter Approved 2003 p. 97).

## Transport

### Raider (Codex Dark Eldar 1st printing) (p. 10)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 55 | 10 | 10 | 10 | 4 | fast, skimmer, open-topped |

Crew: Dark Eldar Warriors; Transport note: Up to ten Dark Eldar.

Equipment: dark lance.

Options:
- replace dark lance with disintegrator (+5 pts)
- may take items from the Armoury

- Chapter Approved 2003 correction (p. 99, reprinted 2004): a Raider may take any of the eight vehicle upgrades at the Raider price; scaling nets cannot be combined with scythes or slave snares. The codex as printed has no vehicle upgrades.
- The upgrade costs are added to the +55 points the squad pays for the Raider.
- May not use Fleet of Foot.
- Per the Q&A a squad may move in the Raider, disembark, run with Fleet of Foot in the Shooting phase and still assault.

## Armoury

**Single handed weapons:** Agoniser 20; Close combat weapon 1; Destructor 15; Poisoned blades 5; Power weapon 15; Scissorhand 5; Splinter pistol 1; Stinger 5.

**Two handed weapons:** Hellglaive 5; Punisher 20; Splinter rifle 2.

**Wargear:** Crucible of Malediction 20; Combat drugs 25; Gruesome talisman 2; Haywire grenades 4; Hell mask 5; Hellion skyboard 15; Reaver jetbike 35; Plasma grenades 2; Shadow field 25; Soul seeker ammunition 10; Terrorfex 15; Tormentor helm 5; Trophy rack 5; Webway portal 50.

**Arcane wargear:** Animus Vitae 15; Archangel of Pain 5; Goblet of Spite 5; Mask of the Damned 15; Nightmare Doll 20; Vexantrope 10; Xenospasm 20.

**Vehicle upgrades:** Horrorfex ?; Night Shield ?; Scaling Nets ?; Screaming Jets ?; Scythes ?; Slave Snares ?; Torture Amp ?; Trophy Racks ?.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Splinter pistol | 12" | 3 | 5 | Pistol |
| Splinter rifle | 24" | 3 | 5 | Rapid Fire |
| Splinter cannon | 24" | 4 | 5 | Assault 4 |
| Shredder | 12" | 6 | - | Assault 1, Blast |
| Blaster | 12" | 8 | 2 | Assault 1, Lance |
| Dark lance | 36" | 8 | 2 | Heavy 1, Lance |
| Disintegrator (Maximal) | 36" | 7 | 2 | Heavy 1, Blast |
| Disintegrator (Sustained) | 24" | 4 | 3 | Heavy 3 |
| Destructor | Template | 4 | D6 | Assault 1, Template |
| Stinger | 12" | n/a | 6 | Assault 1 |
| Terrorfex | 12" | n/a | n/a | Assault 1, Blast |
| Xenospasm | 12" | 3 | 3 | Assault 1, Blast, Pinning |
| Horrorfex | 18" | n/a | n/a | Assault 1, Blast |
| Talos sting | 24" | 4 | 5 | Assault 6 |

## Wargear

- **Agoniser** (p. 14): Close combat weapon that needs no roll to wound. Each hit causes a wound on a D6 roll of 4+ whatever the Strength and Toughness, and armour saves are not allowed (invulnerable saves are). A vehicle that is hit takes a glancing hit on a D6 roll of 6, whatever its Armour Value.
- **Blaster** (p. 14): Short-ranged version of the dark lance: any Armour Value above 12 counts as 12. Profile in weapons.yaml.
- **Combat drugs (dispenser)** (p. 14): At the start of any Assault phase the character may pick any number of the six effects below, each lasting for that Assault phase only. Roll one D6 for every effect picked - a double among the dice costs the model 1 wound with no save of any kind, and a triple kills it outright. Picking a single effect is therefore safe.
- **Crucible of Malediction** (p. 14): Used once per battle, in the Shooting phase, by a character who neither moves nor shoots that turn. The nearest enemy psyker takes a Leadership test; if he fails he is removed from play with no save, however many Wounds he has. If he passes, the next nearest psyker tests, and so on until one fails or all have passed.
- **Dark lance** (p. 14): Anti-tank beam that treats any Armour Value above 12 as 12. Profile in weapons.yaml.
- **Destructor** (p. 14): Haemonculi only. Template weapon with no fixed AP: roll a D6 for each model hit and use the result as the AP of that hit. Models hit get no cover save. Profile in weapons.yaml.
- **Disintegrator** (p. 14): Fires in one of two modes, declared before shooting: a single maximal blast or a sustained burst of three shots. Profiles in weapons.yaml.
- **Gruesome talismans** (p. 14): The wearer counts as two models when working out which side outnumbers the other in close combat. It works against every enemy, Daemons included.
- **Haywire grenades** (p. 14): Usable only in an assault against vehicles. The model makes a single attack with no bonus attacks of any kind; if it hits, roll a D6 for the effect.
- **Hellglaive** (p. 14): The Hellions' weapon: it shoots as a splinter rifle and fights as a close combat weapon. When the bearer charges, it adds +1 Strength in the first round of that combat, even if he fired it as a splinter rifle that turn. It needs two hands, so it never combines with another weapon. A character who buys one must also buy a Hellion skyboard.
- **Hellion skyboard** (p. 14): Treated as a jump pack: the rider moves 12" in the Movement phase, ignoring difficult and impassable terrain. The rider's armour save improves by 1.
- **Hell mask** (p. 14): Every enemy fighting the wearer in close combat takes a Leadership test in each round of combat. Those that fail need 6s to hit the wearer that round.
- **Plasma grenades** (p. 14): Cover gives the enemy no advantage in an assault; everyone strikes in Initiative order.
- **Poisoned blades** (p. 14): Hits in close combat wound on 2+ whatever the victim's Toughness. This cannot be combined with the benefit of anything else in close combat - not a power weapon's armour-ignoring attacks, not plasma grenades, not the +1 Attack for a second weapon.
- **Punisher** (p. 15): The Incubi's two-handed power weapon: ignores armour saves and adds +1 to the user's Strength.
- **Reaver jetbike** (p. 15): Uses the jetbike rules and has a turbo-booster. In any Movement phase the booster raises the move to 24"; the model may not shoot or assault that turn, and its save counts as invulnerable for that turn and the enemy's next turn. If one model in a Reaver unit boosts, all must.
- **Scissorhand** (p. 15): Haemonculi only. Works as two sets of poisoned blades: the Haemonculus has +1 Attack in close combat and all his hits wound on 2+.
- **Shadow field** (p. 15): Gives a 2+ invulnerable save. The first time that save is failed the field burns out for the rest of the battle. One per army. The wearer may still use Fleet of Foot despite the 2+ save.
- **Soul seeker ammunition** (p. 15): The model re-rolls missed to-hit rolls, and its target gets no cover save. It only works with a splinter rifle, splinter pistol, tormentor helm or hellglaive.
- **Stinger** (p. 15): Haemonculi only. It has no Strength and always wounds on a D6 roll of 2+. If the target is killed, centre a Blast marker on it and roll to hit the other models under it as for a blast weapon; those hits have Strength equal to the dead model's Toughness and AP equal to its save. Profile in weapons.yaml.
- **Terrorfex** (p. 15): Wrist-mounted grenade launcher. Roll to hit, but there is no roll to wound and no save. If it hits one or more models, their unit takes a Leadership test and is pinned if it fails. Profile in weapons.yaml.
- **Tormentor helm** (p. 15): Worn by Incubi. A built-in splinter pistol fired by thought, usable even with both hands full. The wearer therefore gets the +1 Attack for an additional close combat weapon even while using a two-handed weapon.
- **Trophy rack** (p. 15): When the wearer kills an enemy in close combat he may take the head: +1 Leadership for the rest of the battle. Only the first head counts.
- **Webway portal** (p. 15): The carrier opens it in the Shooting phase of a turn in which he neither moves nor shoots - place a Blast marker touching his base. From then on reserves may arrive on the marker instead of at the table edge, with no scatter and no risk. The portal cannot be destroyed and the carrier is free to move away afterwards.

### Wych weapons

- **Wych weapons** (p. 96): A single category that stands for all the Wyches' gladiatorial weapons. Enemies fighting the bearers count as having no additional close combat weapon, and enemies below Strength 6 halve their Weapon Skill (rounding up) for attacks against them. Full rule: de.wych-weapons in faction.yaml.

### Arcane wargear

- **Animus Vitae** (p. 98): Models captured by a unit that includes the bearer are worth five victory points each instead of one.
- **Archangel of Pain** (p. 98): Used once per battle, in the Shooting phase, in place of firing a weapon. Place the flamer template touching the bearer's base; every unit with a model even partly under it takes an immediate Pinning test with -2 to its Leadership.
- **Goblet of Spite** (p. 98): Succubi only. The Succubus, every model in her unit and every unit with a model in base contact with her or her unit always hit on 3+ in close combat, whatever else applies.
- **Mask of the Damned** (p. 98): An enemy unit that wants to assault the wearer, or the unit the wearer is part of, first takes an unmodified Leadership test. If it fails it may not assault that turn.
- **Nightmare Doll** (p. 98): The Dark Eldar player may make the opponent re-roll the dice that decide who chooses the table edge or quarter.
- **Vexantrope** (p. 98): A model that wants to attack the wearer in any round of close combat must first pass a Leadership test. If it fails it must direct its attack at a different model within 2", as for a supporting attack.
- **Xenospasm** (p. 98): A terrorfex variant that also wounds. Every non-Dark Eldar unit with models under its Blast marker takes a Pinning test at -1 for each model hit. Profile in weapons.yaml.

### Vehicle upgrades

- **Horrorfex** (p. 99): A larger terrorfex fitted to the vehicle. It may be fired in the Dark Eldar Shooting phase in place of one of the vehicle's other weapons, and works exactly as a terrorfex (p. 15) except that its range is 18".
- **Night Shield** (p. 99): Enemy units that fire at the vehicle add 6" to the distance. If that puts it out of range the shots miss automatically; the extra distance also counts when working out Rapid Fire range.
- **Scaling Nets** (p. 99): A unit may embark on or disembark from the Raider at any point of the Raider's move, not only at the start or the end.
- **Screaming Jets** (p. 99): The vehicle may Deep Strike in scenarios that normally allow Deep Strike.
- **Scythes** (p. 99): Any enemy model that rolls a 1 to hit when attacking the vehicle in an assault takes a Strength 5 hit; normal armour saves apply.
- **Slave Snares** (p. 99): If the Raider passes over an enemy unit in the Movement phase and moves no more than 12" in total that turn, the unit takes D6 Strength 4 hits; normal armour saves apply.
- **Torture Amp** (p. 99): The vehicle may Tank Shock even though it is not a tank.
- **Trophy Racks** (p. 99): Any enemy unit with a model within 6" of the Raider has -1 Leadership.

### Unit equipment

- **Close combat weapon** (p. 6): As the rulebook.
- **Power weapon** (p. 6): As the rulebook: ignores armour saves.
- **Splinter pistol** (p. 13): Profile in weapons.yaml. No wargear entry.
- **Splinter rifle** (p. 13): Profile in weapons.yaml. No wargear entry.
- **Splinter cannon** (p. 13): Profile in weapons.yaml. No wargear entry.
- **Shredder** (p. 13): Profile in weapons.yaml. No wargear entry.
- **Talos sting** (p. 12): The Talos's gun; fired with the Wildfire rule (de.wildfire). Profile in weapons.yaml.
- **Talos claws** (p. 12): The Talos's close combat weapons; see de.talos-claws in units-heavy-support.yaml.
- **Disemboweller Blades** (p. 40): Drazhar's paired blades; see de.disemboweller-blades in units-special-characters.yaml.
- **Decapitator (weapon)** (p. 41): Decapitator's weapon; see de.decapitator-blade in units-special-characters.yaml.
- **Dais of Destruction** (p. 36): Asdrubael Vect's modified Ravager; see de.dais-of-destruction in units-special-characters.yaml.
- **Soul Flayer** (p. 38): Kruellagh's weapon; see de.soul-flayer in units-special-characters.yaml.

