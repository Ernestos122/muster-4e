# Imperial Guard: Codex Imperial Guard 2003

A period army list for play under the 4th edition rules. Source: codex-imperial-guard-4e. Strategy Rating 1. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Formations fill slots** (p. 17). Unlike most armies, one Force Organisation slot is filled by a formation, which may be several squads and vehicles bought together.
- A minimum army is one Command Platoon and two Troops choices.
- Platoon entries in the unit files carry a `platoon` block listing the squads that come with them.

**Platoons** (p. 39, 44, 48). A Command Platoon, Infantry Platoon or Heavy Weapons Platoon is a single choice on the chart, deployed at the same time and rolled for once when in reserve, but each of its squads is a separate unit on the table.
- Each squad may be set up, or arrive from reserve, in a different place and acts on its own afterwards.
- A Conscript Platoon is different. It is one large unit (see conscript-platoon).

**Officers and their Command squads** (p. 38). An Officer is an independent character, but he must stay within 2" of his Command squad and may not leave it. If the squad is wiped out he acts as a normal independent character.

**Leadership** (p. 39). Any Imperial Guard unit within 12" of an Officer may use his Leadership for Morale checks and Leadership tests, unless he is in close combat, falling back or pinned.
- Vox-casters and the master-vox extend this beyond 12" (wargear.yaml).
- Kell's entry calls this the Command special rule.

**Advisors** (p. 40). Commissars, Priests and Sanctioned Psykers are Advisors. Up to five of each may be bought, they use no HQ slot, and every one must be attached to a unit. An Advisor with no unit to join may not be fielded.
- The first Advisor of each type goes to the Command Platoon's Command squad.
- Further ones of that type go to Platoon Command squads (Infantry and Heavy Weapons Platoons).
- Only when every Command squad has one of that type do the rest go, one per squad, to Infantry squads, Armoured Fist squads or Storm Trooper squads.
- Each Advisor joins a separate unit; a unit may hold one Advisor of each type.

**It's For Your Own Good!** (p. 40-41). If a Sanctioned Psyker suffers Perils of the Warp while in a unit that also contains a Commissar, the Commissar shoots him. The Psyker is removed and the power does not work.

**Heavy weapon crews** (p. 38). Heavy weapons are bought for a crew of two models from the squad. The printed price is for the crew, not per model.
- Special weapons, vox-casters and Veteran upgrades go to models that are not part of a crew.
- The Q&A treats the two crew as separate models that share a base only for convenience, so the second man keeps and may fire his own weapon.

**Upgrades go to ordinary squad members** (p. 37). Where a squad may give some models upgraded weapons or equipment, those go to ordinary members of the squad, not to its character.

**Regimental Doctrines** (p. 55-57). Optional system. A regiment built with doctrines has five doctrine points to spend, loses access to ten 'restricted' entries unless it buys them back, and may buy organisations, drills and equipment instead. An army using the plain list is always legal.
- Full data is in doctrines.yaml.
- Allied Guard (for example those inducted into an Inquisition army) may never use doctrines.

## HQ

### Command Platoon (Codex Imperial Guard 2003) (1) (p. 38-39)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Heroic Senior Officer | 70 | 4 | 4 | 3 | 3 | 3 | 4 | 3 | 9 | 5+ |
| Senior Officer | 55 | 4 | 4 | 3 | 3 | 2 | 4 | 3 | 8 | 5+ |
| Junior Officer | 40 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Veteran | +6 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

One HQ choice made of this Command squad plus 0-5 Support squads: up to two each of Fire Support, Anti-tank, Mortar and Special Weapons squads, and up to one Sentinel squadron.

Squad: One Officer and four Guardsmen. The Officer's price includes the four Guardsmen.

Equipment: lasgun; Officer: laspistol, close combat weapon.

Options:
- Officer: may take items from the Armoury
- Any model: replace lasgun with laspistol, close combat weapon (free)
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Up to 2 models: one of: lascannon +25; autocannon +15; missile launcher +15; mortar +10; heavy bolter +10
- Any model: one of: meltagun +10; plasma gun +10; grenade launcher +8; flamer +6
- Up to 1 model: add vox caster (+5 pts)
- Up to 1 model: replace vox caster with master vox (+20 pts). requires option vox-caster; Command Platoon only; 25 points in total with the vox-caster
- Any model: becomes Veteran (+6 pts per model)
- Up to 2 models: one of: company standard +5; medi pack +5. requires option veteran

Transport: chimera.

- The first Advisor of each type must join this squad (ig.advisors).
- Any of the three Officer ranks may lead the Command Platoon. Platoon Command squads elsewhere are always led by a Junior Officer.

### Fire Support Squad (Codex Imperial Guard 2003) (p. 38)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Support squad. Bought only as part of a Command Platoon (0-2) or a Heavy Weapons Platoon; never a choice by itself.

Squad: Six Guardsmen forming three heavy weapon crews. 35 points plus the three heavy weapons.

Equipment: lasgun.

Options:
- crews 3, models_per_crew 2: one of: heavy bolter +15; autocannon +20. Compulsory: each of the three crews takes one, priced per crew

### Anti-tank Support Squad (Codex Imperial Guard 2003) (p. 38)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Support squad. Bought only as part of a Command Platoon (0-2) or a Heavy Weapons Platoon; never a choice by itself.

Squad: Six Guardsmen forming three heavy weapon crews. 35 points plus the three heavy weapons.

Equipment: lasgun.

Options:
- crews 3, models_per_crew 2: one of: lascannon +25; missile launcher +20. Compulsory: each of the three crews takes one, priced per crew

### Mortar Support Squad (Codex Imperial Guard 2003) (p. 38)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Support squad. Bought only as part of a Command Platoon (0-2) or a Heavy Weapons Platoon; never a choice by itself.

Squad: Six Guardsmen forming three heavy weapon crews. 80 points for the squad.

Equipment: lasgun, mortar.

### Special Weapons Support Squad (p. 39)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Support squad. Bought only as part of a Command Platoon (0-2); never a choice by itself.

Squad: Six Guardsmen. 35 points plus weapons.

Equipment: lasgun.

Options:
- Any model: replace lasgun with laspistol, close combat weapon (free)
- Up to 3 models: one of: meltagun +15; flamer +9; grenade launcher +12; sniper rifle +10; demolition charge +10
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Whole squad: add melta bombs (+5 pts per model)

- Special weapons cost more here than in other squads (meltagun 15, flamer 9, grenade launcher 12).
- The grenade options are joined by 'or' in the book.

### Sanctioned Psyker (Codex Imperial Guard 2003) (0-5) (p. 40)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Sanctioned Psyker | 12 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 8 | 5+ |

Squad: Each Psyker is bought singly and joins a separate unit.

Equipment: laspistol, close combat weapon.

Options:
- Whole squad: may take items from the Armoury
- One power rolled at random on the Sanctioned Psyker table (psychic.yaml). No cost.

### Commissar (Codex Imperial Guard 2003) (0-5) (p. 41)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Commissar | 40 | 4 | 4 | 3 | 3 | 2 | 4 | 2 | 10 | 5+ |

Squad: Each Commissar is bought singly and joins a separate unit.

Equipment: laspistol, close combat weapon.

Options:
- Whole squad: may take items from the Armoury

**Summary Execution.** When a unit with a Commissar fails a Morale check for any reason, he executes the Officer or Sergeant leading it. That model is removed as a casualty, the check counts as passed, and the unit fights on under the Commissar.
- While the unit's own Officer or Sergeant is alive, the Commissar's presence adds +1 to that leader's Leadership for tests affecting the unit.
- Q&A: the +1 lasts only while that leader lives. Once he is dead the unit uses the Commissar's own Leadership of 10.
- Q&A: with a Commissar in the Command squad, the +1 also applies to the Leadership the Officer lends to units within 12".

- If the Officer he is attached to has a Chimera, the Commissar may ride in it.

### Priest (0-5) (p. 41)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Priest | 40 | 3 | 3 | 3 | 3 | 2 | 4 | 2 | 8 | - |

Squad: Each Priest is bought singly and is attached to a unit.

Equipment: close combat weapon.

Options:
- Whole squad: may take items from the Armoury

**Fanatical.** While the Priest lives, he and the unit he is assigned to may re-roll failed rolls to hit, once, in a turn in which they charge.

**Righteous Fury.** A unit that includes a Priest must charge in the Assault phase if an enemy is within reach, and always counts as having moved, so it can never fire heavy weapons.

### Lord Castellan Ursarkar E. Creed and Colour Sergeant Jarran Kell (0-1) (p. 50)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Creed | 125+ | 4 | 4 | 3 | 3 | 3 | 4 | 3 | 10 | 4+ |
| Kell | 0 | 5 | 5 | 3 | 3 | 3 | 4 | 3 | 8 | 4+ |

Squad: Creed and Kell, always taken together as one HQ choice.

Equipment: carapace armour; Creed: trademark item, refractor field, carapace armour, matched hellpistols; Kell: medallion crimson, carapace armour, regimental standard, power fist, power weapon.

**Creed and Kell.** The two are bought together for 125 points and fill one HQ slot. On the table each is an independent character and they may separate and join different units.
- Victory Points are scored only for wounds on Creed. Kell is worth nothing.
- If the Command Platoon has a Chimera, Creed and Kell may take it over, leaving its owners on foot. This must be declared before deployment starts.

**Iron Discipline (Creed and Kell).** Both have the Iron Discipline ability described in the doctrines (doctrines.yaml, ig.doctrine.iron-discipline), at no cost and whether or not the army uses doctrines.

**Master Strategist.** Where the mission is chosen by Strategy Rating, an army with Creed always chooses. It may also either win the roll for table edge automatically or ask for the first-turn dice to be re-rolled.

**Bodyguard.** At the start of either player's Assault phase, Kell may swap places with Creed if within 2" of him. Each then fights the other's opponents.

- Creed's trademark item is his pair of pistols.
- Kell's banner is the 8th Cadian's regimental standard and counts as the one regimental banner the army may have.
- Kell is nominally a sergeant but has every privilege of an Officer, including the Leadership rule (his entry calls it Command).
- They take one HQ slot of their own; the army still needs its Command Platoon.

### Commissar Yarrick (Codex Imperial Guard 2003) (0-1) (p. 52)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Yarrick | 146 | 5 | 4 | 3 | 3 | 3 | 4 | 3 | 10 | 4+ |

Equipment: storm bolter, master crafted weapon, laspistol, carapace armour, force field, bale eye, battle claw, medallion crimson.

**Force Field.** Each time Yarrick is hit, roll a D6 and subtract it from the Strength of the attack. At 0 or less the attack is stopped outright.
- No effect on attacks that do not use Strength to cause damage.

**Bale Eye.** Once per Assault phase, at his own Initiative and on top of his normal attacks, Yarrick inflicts one automatic Strength 4, AP - hit on a model in base contact of the Imperial Guard player's choice.

**Leader.** Although a Commissar, the character is not an Advisor. He acts as a normal independent character and may join any squad that has no independent character attached already.
- He never performs a Summary Execution, since any unit he joins is Fearless.
- He does execute a Sanctioned Psyker under It's For Your Own Good.

- Counts as one of the army's HQ choices.
- Fearless here means he never takes Morale checks or Pinning tests and passes this on to any unit he joins.

### Colonel-Commissar Ibram Gaunt (0-1) (p. 53)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Gaunt | 75 | 5 | 4 | 3 (4) | 3 | 3 | 4 | 3 | 10 | 5+ |

Equipment: sword of heironymo, bolt pistol, camo cloak, frag grenades, krak grenades.

**Sword of Heironymo.** A master-crafted power weapon that strikes at Strength 4 (the bracketed value in his profile) and also counts as a trademark item.

**Front-liner.** If an assault is being fought within 12" of Gaunt at the start of the Imperial Guard turn and he is not in combat himself, he must move towards the nearest such combat and charge the enemy in it if he can.
- In a round in which Gaunt charges, every Tanith Imperial Guard model in that combat, Gaunt included, has +1 Attack.

**Camo-cloak.** Adds +1 to any cover save Gaunt is entitled to. It gives no save in the open.

**Leader (Gaunt).** Any Imperial Guard squad within 12" of Gaunt may use his Leadership for all Morale checks and Pinning tests.

- Counts as one of the army's HQ choices.
- Fearless here means he never takes Morale checks or Pinning tests and passes this on to any unit he joins.
- Q&A: the sword's trademark item effect only matters for the Morale check his unit takes if he is killed.

### Colonel Schaeffer's Last Chancers (Codex Imperial Guard 2003) (0-1) (p. 54)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Schaeffer | 75 | 5 | 4 | 3 | 3 | 3 | 4 | 3 | 9 | 4+ |
| Kage | 35 | 4 | 4 | 3 | 3 | 2 | 4 | 3 | 8 | 5+ |
| Last Chancer | 11 | 3 | 4 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

An HQ choice. With more than 8 models (Schaeffer and Kage included) it also takes one Troops slot; with more than 16, two Troops slots.

Squad: Colonel Schaeffer, Lieutenant Kage and 4-20 Last Chancers.

Equipment: lasgun, frag grenades, krak grenades; Schaeffer: power weapon, plasma pistol, carapace armour, bionics, macharian cross, medallion crimson, frag grenades, krak grenades; Kage: bolt pistol, close combat weapon, frag grenades, krak grenades.

Options:
- Any model: one of: shotgun; laspistol and close combat weapon
- Any model: becomes Specialist (+5 pts per model)
- Up to 2 models: one of: lascannon +25; missile launcher +15; autocannon +15; heavy bolter +10; mortar +10. requires option specialist
- Any model: one of: meltagun +10; plasma gun +10; flamer +6; grenade launcher +8; sniper rifle +10; demolition charge +10. requires option specialist
- Any model: add vox caster (+5 pts). requires option specialist
- Any model: becomes Psyker (+5 pts). requires option specialist; Same profile; one power rolled on the Sanctioned Psyker table (psychic.yaml)

Transport: chimera.

**Sub-Units.** At the start of each game the Last Chancers, Schaeffer and Kage included, are split into at most five sub-units of any size, even a single model.
- Both members of a heavy weapon team go in the same sub-unit.
- No sub-unit may hold more than one demolition charge.

**Schaeffer and Kage.** Both are independent characters, but each must stay within 2" of the sub-unit he is assigned to and may not leave it. If it is wiped out he acts as a normal independent character.

**Doctrines (Last Chancers).** The Last Chancers can never be upgraded with doctrines.

**Harsh Discipline.** While Schaeffer is alive, every sub-unit automatically passes all Morale checks, Leadership tests and Pinning tests.

**Crazy.** Kage's 5+ save is an invulnerable save. When he attacks a sentry the alarm is raised only on a 6.

**Deep Strike (Last Chancers).** A sub-unit with no Chimera may start in reserve and arrive by Deep Strike when the mission allows it. Likewise a sub-unit with no Chimera may Infiltrate when the mission allows.

- Schaeffer and Kage must be used exactly as printed.
- The 5-point specialist upgrade comes on top of the weapon price, so a specialist with a meltagun costs 11 + 5 + 10.
- Weapons bought from the specialist lists cannot be master-crafted. The two-weapon, one two-handed limit applies.
- Schaeffer's 'power sword' is recorded as a power weapon.
- Q&A: sub-units count as normal units for table quarters and objectives.
- Q&A: an army made only of Last Chancers, led by Schaeffer, needs no Command Platoon.
- Q&A: a specialist may become a Psyker even if the regiment's doctrines do not include Sanctioned Psykers.

## Elites

### Hardened Veterans (Codex Imperial Guard 2003) (0-1) (p. 42)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Veteran | 8 | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 8 | 5+ |
| Veteran Sergeant | 13 | 3 | 4 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Squad: Veteran Sergeant and 4-9 Veterans.

Equipment: lasgun.

Options:
- Any model: one of: shotgun; laspistol and close combat weapon
- Up to 2 models: one of: lascannon +25; autocannon +15; mortar +10; heavy bolter +10; missile launcher +15
- Up to 3 models: one of: meltagun +10; plasma gun +10; grenade launcher +8; flamer +6
- Any model: add vox caster (+5 pts)
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Veteran Sergeant: may take items from the Armoury

Transport: chimera.

- Infiltrates only when the mission allows it and the squad has no transport, which matches the core rule.
- The book joins the two grenade options with 'or' (ig.call.frag-or-krak).

### Ogryns (Codex Imperial Guard 2003) (p. 42)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ogryn | 25 | 4 | 3 | 5 (6) | 4 | 3 | 3 | 2 | 8 | 5+ |
| Ogryn Bone 'ead | +10 | 4 | 3 | 5 (6) | 4 | 3 | 3 | 3 | 9 | 5+ |

Squad: 3-10 Ogryns.

Equipment: ripper gun, frag grenades.

Options:
- Up to 1 model: becomes Ogryn Bone 'ead (+10 pts)

Transport: chimera.

**Ogryn-proof.** A ripper gun swung as a club gives +1 Strength in close combat. This is the bracketed value in the profile.

**It's Dark in Dere!.** Ogryns will only board a Chimera if an Officer or a Commissar is within 12" of at least one of them at that moment.
- They may start the game already mounted, and may always disembark freely.
- Ignored if the squad is led by a Bone 'ead.

**Bulky.** Each Ogryn takes up two places in a transport vehicle.

- The summary (p. 63) prints Strength 5 for both profiles; the bracketed 6 in the entry is Strength with the ripper gun in close combat.

### Storm Troopers (Codex Imperial Guard 2003) (p. 43)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Storm Trooper | 10 | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 8 | 4+ |
| Storm Trooper Sergeant | 10 | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 8 | 4+ |
| Veteran Sergeant | +6 | 3 | 4 | 3 | 3 | 1 | 3 | 2 | 8 | 4+ |

Squad: Sergeant and 4-9 Storm Troopers.

Equipment: hellgun, targeter, frag grenades, krak grenades; Sergeant: hellpistol, close combat weapon, frag grenades, krak grenades.

Options:
- Up to 2 models: one of: meltagun +10; plasma gun +10; flamer +6; grenade launcher +8
- Whole squad: add melta bombs (+4 pts per model)
- Up to 1 model: becomes Vox-operator with vox caster (+5 pts)
- Sergeant: becomes Veteran Sergeant (+6 pts)
- Whole squad: infiltrate (+1 pts per model). requires no transport
- Whole squad: storm trooper deep strike (+1 pts per model). requires no transport

Transport: chimera.

**Deep Strike (Storm Troopers).** For +1 point per model a squad with no transport may arrive by Deep Strike in missions that allow it.

- Infiltrate and Deep Strike may both be bought for the same squad; each needs the mission to allow it.
- A Storm Trooper Sergeant may buy a power weapon from the Armoury once he is a Veteran Sergeant.
- Under the Grenadiers doctrine, Storm Trooper squads bought as Troops may not buy Infiltrate or Deep Strike.

### Ratling Squad (Codex Imperial Guard 2003) (0-1) (p. 43)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Ratling | 11 | 2 | 4 | 2 | 2 | 1 | 4 | 1 | 6 | 5+ |

Squad: 3-10 Ratlings.

Equipment: sniper rifle.

**Go to Ground.** Ratlings in cover add +1 to their cover save. If they must take a Morale check for 25% shooting casualties while in cover, they may choose to be pinned instead of testing.
- Q&A: the choice is made in place of the Morale check, not after rolling it.

### Techpriest Enginseers (0-1) (p. 43)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Enginseer | 45 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 8 | 3+ |
| Technical Servitor | 10 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 8 | 5+ |
| Combat Servitor | 25 | 4 | 3 | 3 | 3 | 1 | 3 | 1 | 8 | 4+ |
| Gun Servitor | 10+ | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 8 | 4+ |

Squad: One or two Enginseers as a single Elites choice; each may have up to four Servitors.

Equipment: laspistol, power weapon, servo arm; Technical Servitor: ; Combat Servitor: power fist, close combat weapon; Gun Servitor: .

Options:
- Any model: may take items from the Armoury
- Any model: one of: multi melta +25; heavy bolter +15; plasma cannon +35

Transport: chimera.

**Enginseer as a character.** An Enginseer on his own is an independent character. With Servitors he must stay in coherency with them and lead them, becoming an independent character again if they are all destroyed.

**Blessing of the Machine-God.** An Enginseer who starts the turn touching a damaged vehicle may try to repair it. On a D6 roll of 6+ one Immobilised or Weapon Destroyed result of his choice is fixed.
- +1 to the roll for each Technical Servitor with him.

- Servitors are Armoury wargear, so their whole cost counts against the Enginseer's 50-point limit (Q&A).
- If an Enginseer is removed as a casualty his Servitors are removed as well (Q&A).
- The Q&A confirms the Combat Servitor's WS 4 is intended, though the Daemonhunters one has WS 3.

## Troops

### Infantry Platoon (Codex Imperial Guard 2003) (p. 44)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Junior Officer | 40 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Veteran | +6 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

One Troops choice made of this Command squad plus 2-5 Infantry squads, and optionally one Remnant squad.

Squad: Command squad: Junior Officer and four Guardsmen. His price includes the four Guardsmen.

Equipment: lasgun; Officer: laspistol, close combat weapon.

Options:
- Officer: may take items from the Armoury
- Any model: replace lasgun with laspistol, close combat weapon (free)
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Up to 2 models: one of: lascannon +25; autocannon +15; missile launcher +15; mortar +10; heavy bolter +10
- Any model: one of: meltagun +10; plasma gun +10; grenade launcher +8; flamer +6
- Up to 1 model: add vox caster (+5 pts)
- Any model: becomes Veteran (+6 pts per model)
- Up to 2 models: medi pack +5. requires option veteran

Transport: chimera.

- Each Infantry Platoon in the army allows one Conscript Platoon and one Armoured Fist squad.

### Infantry Squad (Codex Imperial Guard 2003) (p. 44)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Sergeant | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +6 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Bought only as part of an Infantry Platoon (2-5 squads); never a choice by itself.

Squad: Sergeant and nine Guardsmen. 60 points plus weapons and upgrades.

Equipment: lasgun; Sergeant: laspistol, close combat weapon.

Options:
- Sergeant: one of: shotgun; lasgun
- Up to 2 models: one of: missile launcher +15; lascannon +25; autocannon +15; mortar +10; heavy bolter +10
- Up to 1 model: one of: meltagun +10; plasma gun +10; grenade launcher +8; flamer +6
- Any model: add vox caster (+5 pts)
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Sergeant: becomes Veteran Sergeant (+6 pts)

- No transport option.
- The book joins the two grenade options with 'or' (ig.call.frag-or-krak).

### Remnant Squad (p. 44)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 6 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Sergeant | 6 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +6 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

One under-strength squad that a platoon with at least two full Infantry squads may add; never a choice by itself.

Squad: Sergeant and 4-8 Guardsmen at 6 points each.

Equipment: lasgun; Sergeant: laspistol, close combat weapon.

Options:
- Sergeant: one of: shotgun; lasgun
- Up to 1 model: one of: meltagun +10; plasma gun +10; grenade launcher +8; flamer +6
- Any model: add vox caster (+5 pts)
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Sergeant: becomes Veteran Sergeant (+6 pts)

**Remnants.** A platoon with at least two full Infantry squads may add one further squad below full strength, made of a Sergeant and four to eight Guardsmen.

- May not include a heavy weapon crew; every other Infantry squad option is open to it.
- The price is read as 6 points for every model, Sergeant included (ig.call.remnant-price).

### Conscript Infantry Platoon (p. 45)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Conscript | 4 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 5 | 5+ |

Squad: Two to five squads of ten Conscripts, fielded as one unit of 20-50 models.

Equipment: lasgun.

Options:
- Up to 1 model: one of: flamer +9; grenade launcher +12. One per squad of ten Conscripts
- Up to 2 models: one of: heavy bolter +15; missile launcher +20; autocannon +20. One two-man team per squad of ten Conscripts

**Conscript Platoon.** The whole platoon fights as one unit of 20 to 50 models that must keep normal 2" coherency. Its squads only decide how many special and heavy weapons it may carry.

- The squads of ten exist only to count weapons. One special weapon and one heavy weapon crew per ten Conscripts.
- Not Guard Infantry for doctrines, and gets no benefit from company or regimental standards.

### Armoured Fist Squad (Codex Imperial Guard 2003) (p. 45)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +6 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Squad: Sergeant and nine Guardsmen (the Sergeant uses the Guardsman profile). 60 points plus weapons, upgrades and the compulsory Chimera.

Equipment: lasgun; Sergeant: laspistol, close combat weapon.

Options:
- Sergeant: one of: shotgun; lasgun
- Up to 2 models: one of: lascannon +25; missile launcher +15; autocannon +15; mortar +10; heavy bolter +10
- Up to 1 model: one of: meltagun +10; plasma gun +10; grenade launcher +8; flamer +6
- Any model: add vox caster (+5 pts)
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Sergeant: becomes Veteran Sergeant (+6 pts)

Transport: chimera.

- The squad must be mounted in a Chimera, so its real minimum price is 60 + 70 + the Chimera's turret weapon.
- The book joins the two grenade options with 'or' (ig.call.frag-or-krak).

## Fast Attack

### Hellhound (Codex Imperial Guard 2003) (p. 46)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 115 | 12 | 12 | 10 | 3 | tank |

Crew: Imperial Guard.

Equipment: inferno cannon, heavy bolter.

Options:
- vehicle upgrades: camo netting, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, pintle heavy stubber, rough terrain modification, searchlight, smoke launchers, track guards

**Inferno cannon.** Pick a target unit and place the flamer template anywhere so that it touches as many of its models as possible, with the whole template within 24" and in line of sight. Roll to hit once with the Hellhound's BS.
- On a hit, every model wholly or partly under the template is hit.
- On a miss, each of those models is hit on a 4+ instead.
- Q&A: the template need not point away from the tank, and range and line of sight come before covering the most models.

### Rough Rider Squadron (Codex Imperial Guard 2003) (p. 46)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Rough Rider | 8 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +6 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Squad: Sergeant and 4-9 Rough Riders. The Sergeant uses the Rough Rider profile.

Equipment: laspistol, close combat weapon.

Options:
- Any model: add hunting lance (+3 pts per model). The book offers this to 'the squadron', but models with special weapons or long guns go without a lance. The Q&A confirms the Veteran Sergeant gets one too.
- Any model: one of: lasgun; shotgun
- Up to 2 models: one of: meltagun +10; plasma gun +10; flamer +6; grenade launcher +8
- Whole squad: add krak grenades (+2 pts per model)
- Whole squad: add melta bombs (+4 pts per model)
- Any model: add vox caster (+5 pts)
- Sergeant: becomes Veteran Sergeant (+6 pts)

**Hunting Lance.** A one-use weapon, used automatically in the first close combat the model fights. Its attacks ignore armour saves, and when the model charges it adds +2 Strength and +2 Initiative.
- A model using a lance gets no bonus for an additional close combat weapon.
- Q&A: it works for the first round of that combat only.
- Q&A: if the riders are charged the lance is still used, without the Strength and Initiative bonus.

- Fleet of Hoof is the core Fleet rule. The codex wording (move D6" instead of shooting) says nothing about ignoring difficult terrain and the Q&A ruled that terrain still applied; the 4th edition rule lets the Fleet move ignore it.
- A Rough Rider Sergeant may buy a power weapon from the Armoury once he is a Veteran Sergeant.
- Q&A: riders may use two close combat weapons for the extra attack.

### Sentinel Squadron (Codex Imperial Guard 2003) (p. 47)

| Pts | Front | Side | Rear | BS | WS | S | I | A | Type |
|---|---|---|---|---|---|---|---|---|---|
| 35 | 10 | 10 | 10 | 3 | 3 | 5 | 3 | 1 | walker, open-topped |

Crew: One Guardsman.

Squad: 1-3 Sentinels.

Options:
- Any model: one of: heavy flamer +5; multi laser +10; autocannon +15; lascannon +20. Each Sentinel picks one pattern; a squadron may mix them.
- vehicle upgrades: armoured crew compartment, camo netting, extra armour, hunter killer missile, improved comms, rough terrain modification, searchlight, smoke launchers

- Scouts as the core rule: deployed at the start even where they would normally be held back, and they do not count against any limit on units deployed; then a free normal move after both sides deploy and before the roll for first turn.
- An armoured crew compartment costs 15 points on a Sentinel.

## Heavy Support

### Heavy Weapons Platoon (p. 48)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Junior Officer | 40 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Veteran | +6 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |
| Guardsman | 0 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

One Heavy Support choice made of this Command squad plus 1-3 Support squads chosen from Anti-tank, Fire Support and Mortar squads (units-hq.yaml).

Squad: Command squad: Junior Officer and four Guardsmen. His price includes the four Guardsmen.

Equipment: lasgun; Officer: laspistol, close combat weapon.

Options:
- Officer: may take items from the Armoury
- Any model: replace lasgun with laspistol, close combat weapon (free)
- Whole squad: add frag grenades (+1 pts per model)
- Whole squad: add krak grenades (+2 pts per model)
- Up to 2 models: one of: lascannon +25; autocannon +15; missile launcher +15; mortar +10; heavy bolter +10
- Any model: one of: meltagun +10; plasma gun +10; grenade launcher +8; flamer +6
- Up to 1 model: add vox caster (+5 pts)
- Any model: becomes Veteran (+6 pts per model)
- Up to 2 models: medi pack +5. requires option veteran

Transport: chimera.

### Leman Russ Battle Tank (Codex Imperial Guard 2003) (p. 49)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 140 | 14 | 12 | 10 | 3 | tank |

Crew: Imperial Guard.

Equipment: battle cannon.

Options:
- one of: lascannon +15; heavy bolter +5
- one of: sponson heavy bolters +10; sponson heavy flamers +10. Price is for the pair
- vehicle upgrades: camo netting, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, pintle heavy stubber, rough terrain modification, searchlight, smoke launchers, track guards

### Leman Russ Demolisher (Codex Imperial Guard 2003) (p. 49)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 150 | 14 | 13 | 11 | 3 | tank |

Crew: Imperial Guard.

Equipment: demolisher cannon.

Options:
- one of: lascannon +15; heavy bolter +5
- one of: sponson multi meltas +30; sponson plasma cannons +20; sponson heavy bolters +10; sponson heavy flamers +10. Price is for the pair
- vehicle upgrades: camo netting, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, pintle heavy stubber, rough terrain modification, searchlight, smoke launchers, track guards

### Basilisk (Codex Imperial Guard 2003) (p. 49)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 100 | 12 | 10 | 10 | 3 | tank, open-topped |

Crew: Imperial Guard.

Equipment: earthshaker, heavy bolter.

Options:
- indirect fire (+25 pts)
- vehicle upgrades: armoured crew compartment, camo netting, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, pintle heavy stubber, rough terrain modification, searchlight, smoke launchers, track guards

**Indirect Fire.** For +25 points the crew may fire the Earthshaker at targets it cannot see. Fired that way it is a barrage (Guess range) weapon with a minimum range of 36" and a maximum of 240".

## Transport

### Chimera (Codex Imperial Guard 2003) (p. 45)

| Pts | Front | Side | Rear | BS | Type |
|---|---|---|---|---|---|
| 70 | 12 | 10 | 10 | 3 | tank |

Crew: Imperial Guard; Transport: 12; Fire points: Six hull lasguns, plus one model from the top hatch; Access points: The ramp at the rear of the hull.

Equipment: hull lasguns.

Options:
- one of: multi laser +10; heavy flamer +10; heavy bolter +10
- one of: heavy flamer +5; heavy bolter +5. The entry says it 'may also have' a hull weapon, so this is optional
- vehicle upgrades: camo netting, extra armour, hunter killer missile, improved comms, mine sweeper, pintle storm bolter, pintle heavy stubber, rough terrain modification, searchlight, smoke launchers, track guards

**Chimera fire points.** The six lasguns built into the hull may be fired only by passengers. In addition, one passenger may fire his own weapon from the top hatch, but the Chimera then counts as open-topped against shooting attacks in the next enemy turn.

**Amphibious.** A Chimera treats every water feature as clear terrain when it moves.

- Carries up to 12 models. Ogryns count as two each.
- Units that may buy one are command-platoon, infantry-platoon and heavy-weapons-platoon (for the Command squad), hardened-veterans, ogryns, storm-troopers, techpriest-enginseers, armoured-fist-squad (compulsory) and Last Chancers sub-units.

## Armoury

**Single handed weapons:** Bolt pistol 1; Plasma pistol 10; Power fist 20; Power weapon 5; Force weapon 25; Close combat weapon 1.

**Two handed weapons:** Bolter 1; Eviscerator 25; Shotgun 1; Storm bolter 5.

**Wargear:** Bionics 5; Carapace armour 5; Frag grenades 1; Holy relic 30; Honorifica Imperialis 25; Krak grenades 2; Macharian cross 20; Master-crafted weapon 15; Medallion Crimson 15; Melta bombs 5; Purity seals 5; Refractor field 15; Regimental standard 20; Rosarius 25; Servitor varies; Signum 15; Surveyor 2; Trademark item 10.

**Vehicle upgrades:** Armoured crew compartment 20; Camo netting 1; Extra armour 5; Hunter-killer missile 10; Improved comms 20; Mine sweeper 5; Pintle storm bolter 10; Pintle heavy stubber 12; Rough terrain modification 5; Searchlight 1; Smoke launchers 3; Track guards 10.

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
| Heavy stubber | 36" | 4 | 6 | Heavy 3 |
| Hellpistol | 12" | 3 | 5 | Pistol |
| Hellgun | 24" | 3 | 5 | Rapid Fire |
| Inferno cannon | 24" | 6 | 4 | Heavy 1, Template |
| Lasgun | 24" | 3 | - | Rapid Fire |
| Laspistol | 12" | 3 | - | Pistol |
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

## Wargear

- **Bionics** (p. 34): When the model is killed, lay it on its side instead of removing it. At the start of the next turn roll a D6: on a 6 it stands up again with 1 Wound, otherwise it is removed.
- **Carapace armour** (p. 34): The model's armour save becomes 4+.
- **Company standard** (p. 34): Imperial Guard infantry units with a model within 12" of it may re-roll failed Morale checks.
- **Eviscerator** (p. 34): Two-handed chainsword that counts as a power fist, rolls 2D6 + Strength for armour penetration, and can never be combined with a second close combat weapon.
- **Demolition charge** (p. 34): Thrown in the Shooting phase in place of the model's normal shot, even if it moved. Resolved like an ordnance shot with the large Blast marker, including scatter. One use only.
- **Holy relic** (p. 34): Once per battle, in either player's turn, the bearer may reveal it provided he does not move that turn: all friendly models within 2D6" gain +1 Attack for the rest of the turn.
- **Honorifica Imperialis** (p. 35): The bearer uses the Heroic Senior Officer's profile but keeps his own role: he does not become an Officer or an independent character.
- **Macharian Cross** (p. 35): After all deployment, infiltration and scout moves, but before rolling for first turn, one Infantry squad within 6" of the Officer may be redeployed up to 12", staying inside the mission's deployment rules.
- **Master-crafted weapon** (p. 35): Upgrade to a weapon the model already carries: one failed roll to hit per turn may be re-rolled. Grenades cannot be master-crafted.
- **Master-vox** (p. 35): Upgrade to the vox-caster of the Command Platoon's Command squad: any number of squads with vox-casters may each use that Officer's Leadership for one Morale check or Leadership test per turn, instead of only one squad.
- **Medallion Crimson** (p. 35): The first time the bearer is wounded by an attack that would cause Instant Death, he loses a single Wound instead.
- **Medi-pack** (p. 35): The medic's unit ignores the first failed save it rolls each turn.
- **Purity seals** (p. 35): When the model falls back, roll one extra D6 and discard a dice of your choice. If he is part of a unit the whole unit benefits.
- **Refractor field** (p. 35): 5+ invulnerable save, usable instead of the armour save.
- **Regimental standard** (p. 35): Adds +1 to the Imperial Guard's combat result in any assault at least partly within 6" of it, and also works as a company standard.
- **Rosarius** (p. 35): 4+ invulnerable save, usable instead of the armour save.
- **Servitor** (p. 35): An Enginseer may be accompanied by up to four Servitors of any mix of types; together they form one unit.
- **Servo-arm** (p. 35): In close combat makes one extra power fist attack that hits on 4+, separate from the Enginseer's own attacks.
- **Signum** (p. 35): Each turn, re-roll one missed shooting roll to hit made by the Enginseer or one of his Servitors.
- **Surveyor** (p. 35): If enemy Infiltrators set up within 4D6" of the bearer, he and his unit take a free round of shooting at them before the battle begins, which can make them fall back.
- **Targeter** (p. 36): The model may measure the range to a target before the unit chooses what to shoot at. In a turn it is used, no Guess-range weapons may fire.
- **Trademark item** (p. 36): A unit led in person by the bearer may re-roll failed Morale checks and Pinning tests. If he is killed the unit must at once pass a Morale check or fall back.
- **Vox-caster** (p. 36): If a Command squad has a vox-caster, one squad per turn that also has one may use that Officer's Leadership wherever it is on the table, even if the Command squad is still in reserve.
- **Frag grenades** (p. 34): As the core rules; the codex gives no entry.
- **Krak grenades** (p. 34): As the core rules; the codex gives no entry.
- **Melta bombs** (p. 34): As the core rules; the codex gives no entry.
- **Force weapon** (p. 34): Listed in the Armoury with no rules. The Q&A says to use the standard force weapon, which the 4th edition rulebook now defines.

### Vehicle upgrades

- **Armoured crew compartment** (p. 36): For open-topped vehicles only: the vehicle no longer counts as open-topped.
- **Camo netting** (p. 36): In scenarios with Hidden Set-up the vehicle may be set up hidden anywhere in its deployment zone, not only in or behind terrain.
- **Extra armour** (p. 36): Crew Stunned results count as Crew Shaken.
- **Hunter-killer missile** (p. 36): A single krak missile with unlimited range, usable once per battle. Rolls to hit, wound and penetrate as normal.
- **Improved comms** (p. 36): The Imperial Guard player may re-roll one Reserves roll per turn, and may re-roll the dice that checks whether a preliminary bombardment hits a unit or obstacle.
- **Mine sweeper** (p. 36): The vehicle enters minefields without being attacked, and any minefield it crosses is removed.
- **Pintle storm bolter** (p. 36): A storm bolter that may fire whenever the vehicle is allowed to fire another non-ordnance weapon.
- **Pintle heavy stubber** (p. 36): A heavy stubber that may fire whenever the vehicle is allowed to fire another non-ordnance weapon.
- **Rough terrain modification** (p. 36): Re-roll a failed Difficult Terrain test, provided the vehicle moves no more than 6" that turn.
- **Searchlight** (p. 36): Under Night Fighting, one enemy unit spotted by the vehicle may be fired on by any other Imperial Guard unit with range and line of fire. In return, any enemy unit may fire at the vehicle in the next enemy turn.
- **Smoke launchers** (p. 36): As the core rule.
- **Track guards** (p. 36): On a D6 roll of 4+ an Immobilised result is treated as Crew Stunned instead. The book adds that this applies even if the vehicle has extra armour.

### Unit equipment

- **Hunting lance** (p. 46): See the Rough Rider squadron entry.
- **Two matched hellpistols** (p. 50): Creed's pistols: fired as one twin-linked hellpistol, and count as an additional close combat weapon in an assault.
- **Force field** (p. 52): See Commissar Yarrick.
- **Bale Eye** (p. 52): See Commissar Yarrick.
- **Battle claw** (p. 52): Yarrick's claw: counts as a power fist.
- **Sword of Heironymo** (p. 53): See Colonel-Commissar Gaunt.
- **Camo-cloak** (p. 53): See Colonel-Commissar Gaunt.
- **Hull lasguns** (p. 45): Six lasguns in a Chimera's hull that only its passengers may fire.

## Psychic powers

- Each Sanctioned Psyker has a single power, found by rolling a D6 on this table. `roll` is the D6 result.
- Powers cost no points.
- Using a power needs a Psychic test unless the entry says otherwise.
- A Last Chancer specialist upgraded to a Psyker (+5 points) rolls on the same table.

- **No usable power** (0 pts): The Psyker has no power he can use in this battle.
- **Telepathic order** (0 pts): If the test is passed, any Officer in the Psyker's squad extends his Leadership radius from 12" to 18" until the start of the next Imperial Guard turn.
- **Psychic ward** (0 pts): When a psychic power would affect the Psyker or the unit he is with, he takes a Psychic test. If he passes, roll a D6: on 4+ the power is cancelled.
- **Psychic lash** (0 pts): Tested at the start of the Imperial Guard Assault phase and lasts until the start of the next one. In a close combat where the Psyker could make at least one attack, he instead makes D3 Attacks at Strength 3 whose wounds ignore armour saves, even if he is not in base contact with the target.
- **Machine curse** (0 pts): Usable in any Assault phase instead of normal attacks. Test at the start of the phase; if passed the Psyker makes a single close combat attack against a vehicle and, if it hits, rolls a D6 for the effect.
- **Lightning arc** (0 pts): Used in the Imperial Guard Shooting phase instead of firing a weapon.

