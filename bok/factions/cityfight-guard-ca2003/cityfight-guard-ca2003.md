# Cityfighting Imperial Guard: Chapter Approved 2003

A period army list for play under the 4th edition rules. Source: chapter-approved-2003. Strategy Rating 1. Generated from the YAML in this folder; `p.` is the printed page.

## Army special rules

**Cityfight Veterans** (p. 31). Four rules shared by every unit in the army.
- 1. They roll one extra dice for difficult terrain tests in the city.
- 2. A unit that did not move in the Movement phase reduces its target's cover save by 1, on top of any other modifier.
- 3. A model buying from the Imperial Guard Armoury may spend only 25 points on weapons and wargear, not the usual 50. Everything bought must be shown on the model.
- 4. They are always the defenders in any scenario that has attackers and defenders.

**Desperate measures** (p. 31). The player must spend 2D6 x 10 points of the army's total on nine named items from the Attackers and Defenders Armoury of Codex Battlezone Cityfight, whatever mission is played. See `desperate_measures`.

**Guerrillas - Cityfighting Battle Honours** (p. 32). Guerrillas are Hardened Veterans who give up the Hardened Fighters and Steadfast honours and roll twice on the Cityfighting Battle Honours chart before deployment.
- 1 City Fighters: +1 to the unit's cover save when in cover.
- 2 Citizens: may re-roll any Reserves roll it has to make.
- 3 Tank Hunters: always passes tank shock tests and adds +1 to all Armour Penetration rolls.
- 4 Sewer Rats: may deploy by the Subterranean Movement scenario rules (Cityfight book) even where the scenario does not use them.
- 5 Stealthy: sets up as Infiltrators; if the scenario does not allow them, the unit makes a free move straight after both sides have deployed.
- 6 Cunning: may place one booby trap of its choice each game, using the Special Equipment section of the Cityfight book. A single building that is the objective may not be booby-trapped.

**Loners (Urban Snipers)** (p. 32). Up to three Urban Snipers are bought as one Elites choice. They do not form a unit - each is set up and acts alone.

**Infiltrators (Urban Snipers)** (p. 32). Urban Snipers set up as Infiltrators when the mission allows it; otherwise they deploy normally with the army.

**Concealment** (p. 32). An Urban Sniper in cover improves the cover save by 1 - for example 3+ in a building and 2+ in a heavily constructed building.

**Disappear** (p. 32). Urban Snipers never move. In the owner's Movement phase a Sniper may be taken off the table instead; it cannot return, but does not count as killed for victory points. Urban Snipers cannot claim table quarters or other objectives.

**No Chimera (Ganger Militia)** (p. 32). Ganger Militia can never be given Chimeras, so they cannot be part of a Mechanised Infantry Company.

## HQ

### Commissar (Chapter Approved 2003) (0-2) (p. 31)

## Elites

### Guerrillas (p. 32)

- A separate entry beside Hardened Veterans, not a replacement for it; profile, price and options are the Hardened Veterans entry.
- The two fixed honours of Hardened Veterans are swapped for two rolled on the chart (effects under cfg.guerrillas in faction.yaml).

### Urban Snipers (0-2) (p. 32)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Sniper | 15 | 3 | 4 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |

Squad: Up to three Urban Snipers as one Elites choice; each operates alone.

Equipment: sniper rifle.

- They never move once set up; a Sniper may only be removed from play voluntarily (cfg.disappear).
- They cannot hold objectives or table quarters.
- No options are printed.

## Troops

### Cityfighting Infantry Squad (1+) (p. 33)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Guardsman | 6 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Sergeant | 6 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 7 | 5+ |
| Veteran Sergeant | +10 | 3 | 3 | 3 | 3 | 1 | 3 | 2 | 8 | 5+ |

Squad: One Sergeant and 4-19 Imperial Guardsmen.

Equipment: lasgun.

Options:
- Sergeant: replace lasgun with laspistol, close combat weapon (free)
- Up to 1 model: one of: flamer +3; meltagun +8; plasma gun +8; grenade launcher +8
- Up to 2 models: one of: heavy bolter +10; missile launcher +15; lascannon +20; autocannon +15; mortar +15
- Whole squad: add frag grenades (+1 pts per model)
- Up to 1 model: add comm link (+5 pts)
- Sergeant: becomes Veteran Sergeant (+10 pts)

- At least one must be taken. Bought singly, not as part of a platoon.
- The Veteran Sergeant's Armoury allowance is 25 points (cfg.cityfight-veterans).
- No transport option is printed.

### Ganger Militia (1+) (p. 32)

| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |
|---|---|---|---|---|---|---|---|---|---|---|
| Hive Ganger | 4 | 3 | 3 | 3 | 3 | 1 | 3 | 1 | 5 | - |
| Gang Leader | 35 | 4 | 3 | 3 | 3 | 2 | 4 | 2 | 8 | - |

Squad: One Gang Leader and 5-20 Gangers.

Options:
- Whole squad: one of: laspistol and close combat weapon; autopistol and close combat weapon; shotgun; lasgun; autogun
- Up to 1 model: one of: flamer +3; meltagun +8; heavy stubber +8; grenade launcher +8
- Up to 1 model: one of: heavy bolter +10; missile launcher +15; lascannon +20; plasma cannon +20. A different model from the one with the special weapon. No two-man crew is asked for.
- Gang Leader: may take items from the Armoury. May take items normally reserved for Officers. The 25-point cap is the army-wide rule.

- At least one must be taken.
- No armour save is printed for either profile.
- Same unit as steel-legion/hive-gang-militia (Codex Armageddon p. 30): profiles and prices are identical.

### Armoured Fist Squad (Chapter Approved 2003) (0-1) (p. 31)

## Heavy Support

### Leman Russ Battle Tank (Chapter Approved 2003) (0-1) (p. 31)

### Leman Russ Exterminator (Chapter Approved 2003) (0-1) (p. 31)

### Leman Russ Demolisher (Chapter Approved 2003) (0-1) (p. 31)

### Basilisk (Chapter Approved 2003) (0-1) (p. 31)

### Griffon (Chapter Approved 2003) (0-1) (p. 31)

## Weapons

| Weapon | Range | S | AP | Type |
|---|---|---|---|---|
| Heavy stubber | 36" | 4 | 6 | Heavy 3 |

