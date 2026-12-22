# Necrons: Chapter Approved 2002

A period army list for play under the 4th edition rules. Source: chapter-approved-2002. Strategy Rating 3. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Necron** (p. 22-23). Lords, Immortals, Warriors and Destroyers carry this rule. They use the list's Morale, Phase Out and We'll Be Back rules.

**Morale** (p. 18). Necrons take Morale checks as the rulebook says. A Necron unit that is falling back regroups automatically if it is assaulted, or if an enemy unit advances after it having broken it in an assault; it regroups at the end of its fall back move in the same way as Space Marines.
- Necrons caught in a crossfire are removed with no chance to self-repair.

**Phase Out** (p. 18). When the army is down to 25% or less of its starting number of models, counting destroyed and damaged models as lost, it vanishes and the enemy wins outright whatever the mission says.
- The book's example: an army of 50 models phases out at 12 or fewer.
- Scarabs are not counted in the army's total or in what remains, and they vanish with the army.

**We'll Be Back!** (p. 18). A Warrior, Immortal or character that would be removed as a casualty is laid on its side as damaged instead. Damaged models ignore coherency and cannot be attacked. At the start of each Necron turn roll a D6 for each one that may try to repair.
- A damaged Warrior or Immortal rolls only if a functional Necron of the same type is within 6 inches; otherwise it is removed. A Lord always rolls.
- 1-3: removed as a casualty. 4-6: stands up with 1 Wound (a Lord too, unless he has a Phylactery).
- No roll for models killed by a weapon that causes instant death (Strength double their Toughness) or by a power weapon in close combat.
- A repaired Warrior or Immortal at once moves to join the nearest unit of its type and into coherency if not within 2 inches, then acts with that unit; any move the unit already made is ignored.

**Gauss weapons** (p. 19). Against living targets any to-wound roll of 6 wounds whatever the Toughness, with saves as normal. Against a vehicle an armour penetration roll of 6 always causes at least a glancing hit, even if the armour could not otherwise be beaten.
- A roll that already beats the armour does not add a glancing hit to the penetrating hit.

**Independent Character (Necron Lord)** (p. 22). The Necron Lord is an independent character under the rulebook's character rules.

**Scarabs** (p. 23). Scarabs move and fight as jetbikes but do not get the +1 Toughness. They cannot capture table quarters, hold objectives or count as surviving troops in a Meat Grinder battle.

**Self-Destruct (Scarabs)** (p. 23). In the Assault phase any Scarab may blow itself up instead of attacking. Each one is worked out as a close combat attack at Initiative 10 that automatically hits every model in base contact at Strength 3, AP 2; roll to wound and save as normal.
- Against vehicles the armour penetration is 3+2D6.
- Opponents in cover still strike first, since Scarabs have no frag grenades.
- The Scarab is destroyed with no save; its loss does not count toward Phase Out.

**Destroyers** (p. 23). Destroyers count as jetbikes under the rulebook. A damaged Destroyer that repairs itself is replaced by a single Necron Warrior with a gauss flayer.

## HQ

### Necron Lord (Chapter Approved 2002) (p. 22)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Necron Lord | 100 | 4 | 4 | 5 | 5 | 3 | 4 | 3 | 10 | 3+ |

Equipment: staff of light.

Options:
- Whole squad: up to 100 points of equipment from the Necron Wargear section

- The Staff of Light shoots with the profile in weapons.yaml and counts as a power weapon in the Assault phase.
- He always gets a self-repair roll, whether or not another Necron is near.

## Elites

### Necron Immortals (p. 22)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Necron Immortal | 28 | 4 | 4 | 4 | 5 | 1 | 2 | 1 | 10 | 3+ |

Squad: 5-10 Necron Immortals.

Equipment: gauss blaster.

Options:
- Whole squad: add disruption field (+2 pts per model)

## Troops

### Necron Warriors (p. 23)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Necron Warrior | 18 | 4 | 4 | 4 | 4 | 1 | 2 | 1 | 10 | 3+ |

Squad: 5-10 Necron Warriors.

Equipment: gauss flayer.

Options:
- Whole squad: add disruption field (+2 pts per model)

- A repaired Destroyer returns as a Necron Warrior with a gauss flayer (ncc.destroyers).

## Fast Attack

### Necron Scarabs (p. 23)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Necron Scarab | 6 | 4 | 0 | 3 | 3 | 1 | 2 | 1 | 10 | 4+ |

Squad: 5-10 Necron Scarabs.

- No weapons. Toughness 3 is final; the jetbike +1 does not apply.
- Not counted for Phase Out and never a scoring unit.
- The entry has no 'Necron' rule line, so no self-repair.

### Necron Destroyers (p. 23)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Necron Destroyer | 50 | 4 | 4 | 4 | 4(5) | 1 | 2 | 1 | 10 | 3+ |

Squad: Squadron of 3-5 Necron Destroyers.

Equipment: gauss cannon.

Options:
- Up to 1 model: replace gauss cannon with heavy gauss cannon (+10 pts)

- Toughness is printed 4(5): the bracketed value includes the jetbike bonus.
- One Destroyer per squadron may carry the heavy gauss cannon.

## Armoury

**Wargear:** Disruption Field 5; Gaze of Flame 15; Phylactery 15; Phase Shifter 30; Nightmare Shroud 50; Veil of Darkness 60.

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Gauss flayer | 24" | 4 | 5 | Rapid Fire |
| Gauss blaster | 24" | 5 | 4 | Assault 2 |
| Gauss cannon | 36" | 6 | 4 | Heavy 3 |
| Heavy gauss cannon | 36" | 9 | 3 | Heavy 1 |
| Staff of Light | 12" | 5 | 3 | Assault 3 |

## Wargear

- **Disruption Field** (p. 20): Used in assaults against vehicles. A hit by a model with the field causes a glancing hit on an armour penetration roll of 6 whatever the Armour Value, as gauss weapons do. A model using it makes only one Attack, with no bonus Attacks of any kind.
- **Gaze of Flame** (p. 20): Models that charge the Necron Lord get no bonus Attack for charging, even those normally immune to such effects. Enemy units in an assault that involves him take a further -1 to their Leadership.
- **Phylactery** (p. 20): When the Lord makes his self-repair roll, use this table instead of the normal result: he may stand up with more than one Wound.
- **Phase Shifter** (p. 20): The Lord has a 4+ invulnerable save.
- **Nightmare Shroud** (p. 20): Used in the Shooting phase instead of firing a weapon. Every enemy unit within 12" of the Lord takes a Morale check as if it had lost 25% casualties. Units that never fall back are unaffected.
- **Veil of Darkness** (p. 20): At the start of his Movement phase, instead of moving, the Lord and up to one Necron unit within 6" are lifted from the table and placed anywhere using the Deep Strike rule. It works even if they are in base contact with the enemy, who are left behind.

