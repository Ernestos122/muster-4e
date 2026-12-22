# Dark Angels: Codex Dark Angels

A period army list for play under the 4th edition rules. Source: codex-dark-angels. Strategy Rating 3. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Deathwing members and Terminator Honours** (p. 3). Masters, Grand Masters, Librarians, Interrogator-Chaplains and Veteran Sergeants already have Terminator Honours, with the extra Attack built into their profiles.
- They may not buy Terminator Honours again.
- They gain no further Attack from wearing Terminator armour.

**Allies** (p. 5). Outside special scenarios and campaign games, Dark Angels do not fight in an army that has detachments containing Ogryns, Ratlings or any non-human race, and take no allies from the Heroes of the Imperium list.
- Assassins count as barred allies in the same way (Q&A).

**Stubborn** (p. 5). As the universal special rule. Models marked stubborn pass every Morale check automatically, even one they would normally fail automatically, but still test for pinning.
- A stubborn character passes the rule to a unit he leads for as long as he is part of it.
- The book also bars stubborn models from choosing to fall back out of close combat. That choice was a 3rd edition optional rule and does not exist in 4th edition.
- In 4th edition a unit that cannot fall back takes No Retreat! wounds when it loses a combat while outnumbered.

**Intractable** (p. 5). At the start of the Dark Angels turn, roll a D6 for each character, unit or vehicle that has an enemy model within 24", in sight and in range of at least one of its weapons. On a 1 it refuses to move that turn.
- A unit that refuses does not move in the Movement or Assault phase. It may shoot as normal.
- It counts as stubborn for the rest of that turn and the whole of the next enemy turn.
- Ravenwing units and characters never roll.
- An affected unit that wins a combat never makes a sweeping advance; it consolidates instead (Q&A).

**The Ravenwing** (p. 5). Ravenwing bikes, attack bikes and Land Speeders re-roll a failed Difficult Terrain test and can jink for a 6+ invulnerable save against shooting.
- The jink save needs the model to have moved in its previous Movement phase, and is taken instead of the armour save.
- Land Speeders get the jink save even though vehicles normally have no save.
- Ravenwing units and characters ignore Intractable.

**Hunting the Fallen** (p. 5). At the start of every mission, except against Tyranids or Necrons, roll a D6. On a 6 one randomly chosen enemy character knows something about the Fallen and the Dark Angels try to take him alive.
- Any character qualifies, including squad upgrades such as a Veteran Sergeant.
- If a Dark Angel kills him in close combat he is captured. He still counts as killed for every game purpose.
- Where the mission uses Victory Points, the capture is worth D6 x 10 extra points. In other missions the Dark Angels player claims a moral victory whatever the result.
- If he is not captured, the opponent gets those Victory Points instead.
- Against Cypher and his Fallen Angels the roll is skipped: each Fallen Angel captured is worth D6 x 10 Victory Points and each one not captured gives them to the opponent. Cypher must be killed in close combat and fail his final save to be captured.

**Veteran Sergeants** (p. 9). A Veteran Sergeant has Terminator Honours (the extra Attack is already counted) and may take equipment from the Space Marine and Dark Angels armouries. For +5 points he is also a member of the Deathwing and stubborn.
- A stubborn Veteran Sergeant makes the squad he leads stubborn for as long as he is alive.
- In the parent list this is the option sergeant-honours; the +5 point upgrade is added to each squad that has it.

## HQ

### Dark Angels Hero (Codex Dark Angels) (p. 6)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Leader | 50 | 4 | 4 | 4 | 4 | 1 | 4 | 3 | 9 | 3+ |
| Master | 65 | 5 | 5 | 4 | 4 | 2 | 5 | 4 | 9 | 3+ |
| Grand Master | 80 | 5 | 5 | 4 | 4 | 3 | 5 | 4 | 10 | 3+ |

Equipment: terminator honours.

Options:
- Whole squad: may take items from the Armoury
- may lead a command squad
- Master or Grand Master: becomes Master of the Deathwing (free). If he has a Command squad it must be a Deathwing Command squad; 1 per detachment
- Master or Grand Master: becomes Master of the Ravenwing. 1 per detachment

- An independent character unless he has a Command squad; Hero and Command squad are one HQ choice.
- Terminator Honours are already in the profile; Terminator armour adds no Attack.
- The Master of the Ravenwing is not stubborn and ignores Intractable.
- Only one Grand Master per army (Q&A).

### Dark Angels Librarian (Codex Dark Angels) (p. 6)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Librarian | 85 | 5 | 5 | 4 | 4 | 2 | 5 | 4 | 9 | 3+ |

Equipment: terminator honours.

Options:
- Whole squad: may take items from the Armoury
- may lead a command squad
- Has Weaken Resolve. No other power is offered.

- An independent character unless he has a Command squad; Librarian and Command squad are one HQ choice.
- The entry prints no weapons. A force weapon and psychic hood are bought from the armoury (see librarian_items in armoury.yaml).
- In a Ravenwing army he must take a Space Marine bike and has no Command squad.

### Interrogator-Chaplain (Codex Dark Angels) (p. 7)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Interrogator-Chaplain | 90 | 5 | 5 | 4 | 4 | 2 | 5 | 4 | 9 | 3+ |

Equipment: crozius arcanum, rosarius, terminator honours.

Options:
- Whole squad: may take items from the Armoury
- may lead a command squad

- An independent character unless he has a Command squad; Chaplain and Command squad are one HQ choice.
- In a Ravenwing army he must take a Space Marine bike and has no Command squad.

### Dark Angels Command Squad (Codex Dark Angels) (p. 7)

Taken with a Hero, Librarian or Interrogator-Chaplain; counts as part of that character's HQ choice.

- Built from another squad entry - a Deathwing Terminator squad for the Master of the Deathwing, a Ravenwing Bike or Land Speeder squadron for the Master of the Ravenwing, a Tactical squad for anyone else. Azrael may use any of these.
- 4-9 models, one of whom may be a Sergeant, with that squad type's profile, weapons, options and transports.
- One model may become an Apothecary, one a Techmarine and one a Standard Bearer; each may use the armoury. The book prints no prices for these (provisional - Apothecary 25, Techmarine 45, Standard Bearer 25).
- The squad is paid for at the chosen squad type's cost per model.
- The squad type's own characters (such as a Veteran Sergeant) are available as well as the three specialists.
- A Standard Bearer may carry a Dark Angels Standard or the Chapter banner; Sacred standards and Holy relics are not available.
- In a Deathwing or Ravenwing army only the Master of that company may have a Command squad.
- A Ravenwing Command squad made of Land Speeders has no specialists and only the speeders' own weapon options; one made of bikes has all the usual options (Q&A).
- A Deathwing Command squad of five models or fewer may take a Land Raider (p. 4).

### Commander Azrael (p. 18)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Azrael | 213 | 5 | 5 | 4 | 4 | 4 | 5 | 4 | 10 | 3+ |

Equipment: sword of secrets, lion helm, combi plasma gun, frag grenades, krak grenades.

Options:
- may lead a command squad. May be built from a Deathwing, Ravenwing or Tactical squad

**No Retreat.** While Azrael is on the table every Dark Angel in the army counts as stubborn, Ravenwing included.

**No Surrender.** In a mission with a variable number of turns, the Dark Angels player may re-roll the dice when it would end the game.

- The book allows him in armies of "over 2,000 points", so an army of exactly 2,000 does not qualify.
- Counts as one HQ choice. An independent character unless he has a Command squad.
- He is the army's Grand Master, of which only one is allowed (Q&A).

### Master of the Ravenwing (p. 19)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 255 | 10 | 10 | 10 | 5 | fast, skimmer |

Crew: Grand Master and gunner.

Equipment: twin linked heavy bolter, twin linked assault cannon.

Options:
- may lead a command squad. A Ravenwing Bike squadron or Ravenwing Land Speeder squadron (p. 7)

**The Raven Sword.** Once per turn, if the speeder moves within 2" of an enemy model in the Movement phase, the Master makes one roll to hit that model as a close combat attack at Weapon Skill 5. A hit is Strength 6 with no armour save.
- The enemy may not strike back.
- The speeder may still shoot in the Shooting phase.

**Shield of Night.** The speeder has a 4+ invulnerable save against every glancing or penetrating hit, in place of the 6+ Ravenwing jink save.

**All-Seeing Eye.** While the Master is on the table, one Ravenwing unit of the player's choice may re-roll all its rolls to hit in each Shooting phase.
- In a mission using Night Fighting the player may instead double the distance one unit can see.

- He has no profile of his own; he always rides this Land Speeder, so the model is a vehicle and not an independent character.
- Compulsory HQ of a Ravenwing army. Chosen through the Hero option master-of-the-ravenwing; this entry replaces that Hero's profile and cost.
- Not open-topped, because the crew wear power armour.
- Not stubborn, and ignores Intractable.
- The Q&A describes a later version on a bike (Grand Master 110 points, Master 95, Raven Sword optional at 30) from a revised list that is not in the library.

### Asmodai (p. 20)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Asmodai | 110 | 5 | 5 | 4 | 4 | 2 | 5 | 4 | 9 | 3+ |

Equipment: power weapon, rosarius, blades of reason.

**Master Interrogator.** Each prisoner Asmodai takes with the Blades of Reason is worth 2D6 Victory Points instead of D6.

**Fearful Reputation.** Any enemy unit with a model within 16" of Asmodai takes its Morale checks at -1.

- His wargear line gives a power sword and no crozius arcanum.
- His entry mentions no Command squad, unlike the other HQ characters.

### Ezekiel (Codex Dark Angels) (p. 20)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ezekiel | 225 | 5 | 5 | 4 | 4 | 3 | 5 | 4 | 9 | 3+ |

Equipment: book of salvation, force weapon, psychic hood, bionics, bolt pistol, frag grenades, krak grenades.

Options:
- may lead a command squad
- Has Weaken Resolve.

**Know Thine Enemy.** Before any Dark Angels unit deploys, the Dark Angels player may make the opponent set up D6 units of the Dark Angels player's choosing.
- This overrides any special deployment order in the mission.

- Counts as one HQ choice. An independent character unless he has a Command squad.
- Despite the Grand Master title his profile has Leadership 9.

## Elites

### Deathwing Terminator Squad (Codex Dark Angels) (p. 7)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Terminator | 52 | 4 | 4 | 4 | 4 | 1 | 4 | 2 | 9 | 2+ |

Squad: Deathwing Terminator Sergeant and 4-9 Deathwing Terminators.

Equipment: storm bolter, power fist, terminator armour; Sergeant: storm bolter, power weapon, terminator armour.

Options:
- Any model: replace power fist with chainfist (+5 pts per model)
- Any model: one of: lightning claws pair; thunder hammer and storm shield
- Up to 2 models: one of: assault cannon +20; heavy flamer +10; cyclone missile launcher +20
- Sergeant: may take items from the Armoury

Transport: land raider (squad of 5 or fewer).

- The 2+ save and the extra Attack for Terminator armour are already in the profile.
- The weapon swaps name the power fist, which the Sergeant does not carry; his power sword is changed only through the armoury.
- Deep Strike is the Terminator armour rule; sm.teleport is the parent's 4th edition version of it.
- In a Deathwing army the squad may fill an Elites, Troops, Fast Attack or Heavy Support choice.
- As a Command squad for the Master of the Deathwing it has 4-9 models.

## Troops

### Veteran Sergeant Naaman (p. 19)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Sgt. Naaman | 80 | 4 | 4 | 4 | 4 | 2 | 5 | 2 | 9 | 4+ |

Replaces the Sergeant of one Scout squad and is part of that squad's Troops choice.

Equipment: bolt pistol, close combat weapon, master crafted weapon, frag grenades, melta bombs, auspex, teleport homer.

**Evade Detection.** If Naaman and his squad did not fire in their previous turn, an enemy unit must pass the Night Fighting visibility check before it can shoot at them.
- When the battle is already being fought at night, the distance rolled is halved after the usual multiplication by 3.

**Silent Death.** The squad's pistols are silenced. In a mission using Sentries their fire does not raise the alarm, and a sentry they kill in close combat raises it only on a D6 roll of 6 instead of 4+.

**Brush Aside Blow.** In each round of close combat the first hit scored on Naaman is treated as a miss.

- Both his bolt pistol and his chainsword are master-crafted.
- As a stubborn Veteran Sergeant he makes his squad stubborn while he is alive.
- Infiltrate and Move Through Cover are the parent Scout squad's rules, carried over to him as its Sergeant.

### Dark Angels Tactical Squad (Codex Dark Angels) (p. 8)

- As the parent entry, with two additions - Intractable applies, and a Veteran Sergeant (Terminator Honours) may join the Deathwing for +5 points, making himself and his squad stubborn while he lives.
- The squad type used for a Command squad led by anyone other than the Masters of the Deathwing and Ravenwing.

### Dark Angels Scout Squad (p. 8)

- As the parent entry, with two additions - Intractable applies, and a Veteran Sergeant (Terminator Honours) may join the Deathwing for +5 points, making himself and his squad stubborn while he lives.
- One Scout squad may be led by Veteran Sergeant Naaman in place of its Sergeant (special character, p. 19).

## Fast Attack

### Ravenwing Bike Squadron (Codex Dark Angels) (p. 8)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ravenwing Biker | 45 | 4 | 4 | 4 | 4 (5) | 1 | 4 | 1 | 8 | 3+ |
| Veteran Sergeant | 60 | 4 | 4 | 4 | 4 (5) | 1 | 4 | 2 | 9 | 3+ |
| Attack Bike | 75 | 4 | 4 | 4 | 4 (5) | 1 | 4 | 2 | 8 | 2+ |

Squad: Ravenwing Sergeant and 2-4 Ravenwing bikers, plus an optional attack bike.

Equipment: twin linked bolters.

Options:
- Any model: one of: bolt pistol; close combat weapon
- Up to 2 models: one of: flamer +3; meltagun +10; plasma gun +6
- Sergeant: becomes Veteran Sergeant with terminator honours (+15 pts)
- Sergeant: deathwing sergeant (+5 pts). requires option sergeant-honours; The Veteran Sergeant is stubborn and so is the squad he leads while he is alive
- Up to 1 model: attack bike (+75 pts)

- The Sergeant uses the Ravenwing Biker profile until upgraded.
- Counts as Troops in a Ravenwing army.
- The +5 point stubborn upgrade is a general Veteran Sergeant rule (p. 9); the entry itself does not mention it.
- The attack bike's 1 Wound and 2+ save are as printed; the 4th edition parent attack bike has 2 Wounds and a 3+ save.
- Ravenwing units ignore Intractable.

### Ravenwing Land Speeder Squadron (Codex Dark Angels) (p. 9)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 60 | 10 | 10 | 10 | 4 | fast, skimmer |

Crew: Dark Angels.

Squad: 1-3 Land Speeders.

Equipment: heavy bolter.

Options:
- Any model: add assault cannon (+25 pts per model)

- Not open-topped, because the crew wear power armour.
- Stays a Fast Attack choice in a Ravenwing army.
- The Codex Update (White Dwarf 266, reprinted in Chapter Approved) adds a multi-melta option; see ../dark-angels-update/.
- Ravenwing units ignore Intractable.

### Ravenwing Attack Bike Squadron (Codex Dark Angels) (p. 9)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Attack Bike | 75 | 4 | 4 | 4 | 4 (5) | 1 | 4 | 2 | 8 | 2+ |

Squad: 1-3 Dark Angels attack bikes.

Equipment: twin linked bolters, multi melta, bolt pistol.

- Counts as Heavy Support in a Ravenwing army.
- The 1 Wound and 2+ save are as printed.
- Ravenwing units ignore Intractable.

### Dark Angels Assault Squad (p. 8)

- As the parent entry, with two additions - Intractable applies, and a Veteran Sergeant (Terminator Honours) may join the Deathwing for +5 points, making himself and his squad stubborn while he lives.

### Dark Angels Scout Bike Squadron (p. 8)

- As the parent entry, with two additions - Intractable applies, and a Veteran Sergeant (Terminator Honours) may join the Deathwing for +5 points, making himself and his squad stubborn while he lives.
- Scout bikes are not Ravenwing, so they roll for Intractable and have no jink save.

## Heavy Support

### Dark Angels Devastator Squad (p. 9)

- As the parent entry, with two additions - Intractable applies, and a Veteran Sergeant (Terminator Honours) may join the Deathwing for +5 points, making himself and his squad stubborn while he lives.

## Transport

### Dark Angels Rhino (p. 8)

- As the parent entry; the reprinted profile and cost match it. Intractable applies.

### Dark Angels Razorback (p. 8)

- As the parent entry; the reprinted profile and cost match it. Intractable applies.

## Armoury

**Dark angels wargear:** Lion Helm 35; Sword of Secrets 40; Book of Salvation 40; Blades of Reason 5; Cup of Retribution 40; Standard of Devastation 35; Standard of Fortitude 30; Standard of Retribution 40.

**Librarian items:** Force weapon 40; Psychic hood 25.

## Wargear

- **Blades of Reason** (p. 17): If the bearer is alive at the end of the battle, roll a D6 for every enemy model killed; each 6 is a prisoner worth +D6 Victory Points.
- **Book of Salvation** (p. 17): A holy relic - once per battle the bearer reveals it and Space Marines within 2D6" gain +1 Attack for the turn. If the bearer dies the Dark Angels must recover the book or lose the game.
- **Cup of Retribution** (p. 17): A holy relic. Once per battle, in either player's turn, the bearer reveals it and all Space Marines within 2D6" gain +1 Attack for the rest of that turn.
- **Lion Helm** (p. 17): Carried by a Helmet Bearer, a separate model. Every model within 3" of the Helmet Bearer, friend or foe, has a 4+ invulnerable save against shooting, taken instead of any other save.
- **Standard of Devastation** (p. 17): A Sacred standard. Once per battle, in the enemy Assault phase after charges are declared and before they move, one Dark Angels unit with a model within 6" of the bearer shoots as if it were its own Shooting phase.
- **Standard of Fortitude** (p. 17): A Sacred standard. Once per battle, in your Movement phase, one Dark Angels unit with a model within 6" of the bearer may move and still fire its rapid fire weapons that turn as if it had stayed still.
- **Standard of Retribution** (p. 17): A Sacred standard. Once per battle, in an Assault phase, one Dark Angels unit with a model within 6" of the bearer may re-roll its failed rolls to hit.
- **Sword of Secrets** (p. 17): A power weapon whose wielder strikes at Strength 6 in close combat.

### Unit equipment

- **The Raven Sword** (p. 19): See the Master of the Ravenwing entry.
- **Shield of Night** (p. 19): See the Master of the Ravenwing entry.
- **All-Seeing Eye** (p. 19): See the Master of the Ravenwing entry.

## Psychic powers

- A Dark Angels Librarian has Weaken Resolve and nothing else; the book gives no cost and no way to exchange it.
- The parent's 4th edition power list is not referred to by this book (see parent_mismatches in faction.yaml).

- **Weaken Resolve** (free): Used when an enemy unit with a model within 12" of the Librarian has to take a Morale check. If the Psychic test is passed, that check is rolled on 3D6 added together instead of 2D6.

## Missions and scenarios

### Death by Moonlight (p. 22)

**Set-up**

- Dark Angels set up first, anywhere within 6" of the centre line.
- Orks set up second. Orks on foot deploy between their own table edge and a line 2D6+6" from the centre line.
- Ork vehicles, Dreadnoughts, warbikes, Boar Boyz and support weapons move on in the first Ork turn, from the Ork edge and at least 12" from the table sides.

**Game length:** The Dark Angels take the first turn. Random number of turns.

