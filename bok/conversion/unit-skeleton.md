# Unit skeleton: guidelines for custom and adapted units (draft v0.2)

A standard way to build a unit for 4th edition, whether you are adapting a modern
datasheet or inventing a unit of your own. It is a set of guidelines, not a
formula: you pick each part from tables taken from the period books, and prices
are ranges, not fixed numbers.

Status: draft. Chassis and shells are detailed for Space Marines; the ranges below
also draw on Orks, Eldar, Tyranids, Necrons and the Inquisition lists. The
modern-ability table is drafted from 10th edition terms and is confirmed in plan unit D1.

## Ground rules (lenient by design)

1. **Copy before you convert.** A modern unit that is a period unit under a new
   name or kit uses the period entry unchanged.
2. **Pick, don't calculate.** Statlines, weapons, rules and prices come from the
   tables. No formulas, no decimals.
3. **Round to what exists.** A value between two table entries snaps to the nearer
   one. On a tie, take the option that is simpler to play.
4. **Drop before you invent.** A fiddly modern rule that does not define the unit
   is dropped. A new bespoke rule is the last resort.
5. **Prices are ranges.** Every unit gets a points range and a default inside it
   (normally the middle). Any cost in the range is legitimate; the default is what
   the army builder uses until you change it.
6. **Fix by sliding.** If a unit plays too strong or too weak, slide its cost
   within the range. Only leave the range if sliding to its edge is not enough,
   and note why.
7. **The builder warns, it does not forbid.** Only hard structure is enforced:
   Force Organisation chart, squad size, option counts.

## The five blocks

| Block | Question it answers | Chosen from |
|---|---|---|
| 1. Chassis | What body is it? Statline, unit type, base cost range | Trooper classes below; `chassis.yaml` for exact period profiles |
| 2. Shell | How is the unit organised? Size, leader, weapon slots, extras, transport | `shells.yaml`, in its own army's version |
| 3. Loadout | What does it carry? | The army's period weapons and armoury |
| 4. Rules | What makes it special? **No more than five; aim for four or fewer** | Universal special rules first, then the army's period rules |
| 5. Price | What does it cost? | Sum of the ranges, then a default |

Army-wide rules that every unit in the list has (And They Shall Know No Fear,
the Necron rule, synapse) do not count toward the five.

### 1. Chassis

Pick the class the model belongs to. If a period profile fits, use it exactly;
otherwise take the class's typical statline and adjust by at most two steps.

| Class | Typical profile | Base cost per model | Period examples |
|---|---|---|---|
| Chaff | WS 2-3, T 2-3, save 6+ or none | 3-7 | Gretchin 3, Termagant 7 |
| Light infantry | WS/BS 3, T 3, save 5+ or 4+ | 8-12 | Guardian 8, Stormtrooper 10 |
| Tough light infantry | WS 4, T 4, save 6+ | 8-11 | Ork Boy 8-9 |
| Skilled light infantry | WS/BS 4, T 3, I 5, Ld 9, save 4+ | 12-17 | Dire Avenger 12, Aspect Warriors |
| Power-armoured infantry | WS/BS 4, S/T 4, save 3+ | 13-18 | Scout 13, Space Marine 15, Necron Warrior 18 |
| Elite power armour | As above with WS 5 or built-in special rules | 18-25 | Veteran 18, Grey Knight 25 |
| Heavy infantry | Save 2+ with invulnerable, 2 Attacks | 40-46 | Terminator 40, Grey Knight Terminator 46 |
| Close combat specialist | WS 6, I 6, 2 Attacks, light save | 14-18 | Genestealer 16 |
| Character, lower tier | WS/BS 5, 2 Wounds, 3 Attacks, Ld 9 | 45-100 | Captain 60, Reclusiarch 85, Codicier 100 |
| Character, upper tier | As lower tier with 3 Wounds, Ld 10 | 75-115 | Master 75, Epistolary 115, Necron Lord 100 |

Vehicle hulls (Space Marines so far): light 11/11/10 at 50; medium 13/11/10 at
100-125; heavy 14/14/14 at 235-265; walker 12/12/10 at 80-105; light skimmer
10/10/10 at 50; plus armament.

**Steps** (what a change costs per model, as a range seen across the period lists):

| Step | Cost per model |
|---|---|
| One point of a basic stat (WS, BS, S or I) on ordinary troops | +1 to +3 |
| One save step (for example 4+ to 3+) | +2 to +5 |
| A built-in skill or universal special rule | +1 to +3 |
| Jump pack, wings or similar | +4 to +7 |
| Bike or equivalent mount | +12 to +21 |
| Terminator-class armour | +21 to +25 |
| Second Wound and second Attack | +15 to +18 |
| Squad leader upgrade | +10 to +25 |
| Character upper tier (+1 Wound, +1 Leadership) | +15 |

### 2. Shell

Pick the shell that matches the unit's job: line squad, fire support, assault,
elite, heavy infantry, retinue, mounted squadron, character, minor character,
vehicle, vehicle squadron or walker. Each army has its own version of the same
three decisions (see the cross-army tables below): how the leader is bought, how
many special weapons the squad gets, and what the whole squad can add.

### 3. Loadout

- A weapon with a period namesake uses the period profile.
- A weapon without one is matched to the closest period weapon of the same family
  (bolt, plasma, melta, flame, las, missile, shuriken, blade, fist) and uses that
  profile under its own name. Only if no family fits does it get a new profile.

| Option | Price range |
|---|---|
| Special weapon in a squad (flamer, melta, plasma class) | +5 to +10 |
| Heavy weapon, one per ordinary squad | +5 to +20 |
| Heavy weapon in a unit that can mass them | +15 to +35 |
| Grenades for the whole squad | +1 to +3 per model |
| Close combat upgrade for one model (power weapon to power fist class) | +10 to +30 |
| Dedicated light transport | +30 to +70 |

### 4. Rules

Translate each modern ability with this table, keep the ones that matter most
(five at most), and drop the rest.

| Modern ability | 4th edition form |
|---|---|
| Deep Strike | May Deep Strike |
| Infiltrators | Infiltrate |
| Scouts | Scouts |
| Stealth | Stealth |
| Feel No Pain | Feel No Pain |
| Fights First | Counter-attack, or strikes at Initiative 10 on the charge |
| Leader, bodyguard | Independent character; retinue shell |
| Lone Operative | Independent character targeting rules |
| Objective Control | Dropped; scoring uses the 4th edition scoring-unit rules |
| Transport, Firing Deck | Transport capacity, fire points |
| Re-rolls and +1 to hit against a kind of target | Preferred Enemy, Tank Hunters, or dropped |
| Invulnerable save | Invulnerable save, snapped to 4+, 5+ or 6+ |
| Army rule, detachment rule | A trait-style option for the whole army |
| Stratagem | No stratagem mechanic and no command points. A stratagem tied to one unit may become that unit's ability: at most one per unit, once per game or as a paid upgrade, and it counts toward the unit's 4-5 special rules. A detachment may carry one of its stratagems the same way, inside its trait-style option. Generic and core stratagems are dropped (owner decision, 2026-12-22) |

### 5. Price

Add the ranges: chassis, steps, built-in kit and rules. That gives the unit's
range per model. Choose a default inside it, normally the middle, lower if the
unit lost rules in translation and higher if it kept five. Options are priced
separately from the loadout table. One sanity check: does the default sit near
period units doing the same job? If yes, done.

## Designing a custom unit: checklist

1. What is its job, in one sentence? That picks the shell and the slot.
2. Which class is the model? That gives the statline and base range.
3. Does it need a step (armour, mount, extra Wound)? No more than two.
4. What does it carry? Use period weapons where possible.
5. Which rules define it? List them, cut to five or fewer.
6. Add up the range, pick a default, write the conversion record.
7. Play it; slide the cost if needed.

## Conversion record

Every converted or custom unit carries a record of how it was built:

```yaml
points_range: [14, 18]        # per model, on the profile
points: 16                    # default used by the builder
conversion:
  origin: adapted | custom
  modern_source: {datasheet: "...", edition: 11}
  method: copied | assembled | bespoke
  class: power-armoured infantry
  chassis: sm.marine
  steps: []
  shell: line-squad
  weapon_matches: {bolt-rifle: bolter}
  rules_kept: [...]             # five at most
  rules_dropped: [...]
  calls: ["anything decided by judgement"]
  price_check: {nearest_period_unit: tactical-squad}
  slides: []                    # cost changes after play, with the reason
```

## Check that the skeleton is sound

It has to be able to rebuild the period lists it came from. All 27 period Space
Marines units are covered by a shell, and the basic trooper of every army done so
far falls inside its class range. Specialists such as Rangers and squad leaders
sit above their class because of built-in kit and upgrades, which is what steps
are for. The same check is run as each army is added.

## Cross-army benchmarks (from the 20 period lists done so far)

These let a converted unit be placed against every army, not only its own.

### Basic trooper ladder

| Pts | Trooper | WS BS S T W I A Ld Sv | Squad |
|---|---|---|---|
| 3 | Gretchin (Orks) | 2 2 2 2 1 2 1 5 - | 10-30 |
| 4 | Conscript (Imperial Guard 2003) | 2 2 3 3 1 3 1 5 5+ | 20-50 |
| 6 | Guardsman (Imperial Guard, both codexes) | 3 3 3 3 1 3 1 7 5+ | 10 |
| 7 | Termagant (Tyranids) | 3 3 3 3 1 4 1 5 6+ | 8-32 |
| 7 | Kroot (Tau Empire) | 4 3 4 3 1 3 1 7 - | 10-20 |
| 8 | Guardian (Eldar) | 3 3 3 3 1 4 1 8 5+ | 5-20 |
| 8-9 | Ork Boy | 4 2 3 4 1 2 2 7 6+ | 10-30 |
| 8 | Dark Eldar Warrior | 4 4 3 3 1 5 1 8 5+ | 10-20 |
| 10 | Stormtrooper (Inquisition) | 3 4 3 3 1 3 1 8 4+ | 5-10 |
| 10 | Fire Warrior (Tau Empire) | 2 3 3 3 1 2 1 7 4+ | 6-12 |
| 11 | Battle Sister (Witch Hunters) | 3 4 3 3 1 3 1 8 3+ | 10-20 |
| 12 | Dire Avenger (Eldar) | 4 4 3 3 1 5 1 9 4+ | 5-10 |
| 13 | Space Marine Scout | 4 4 4 4 1 4 1 8 4+ | 5-10 |
| 14 | Blood Claw (Space Wolves) | 3 3 4 4 1 4 1 8 3+ | 8-15 |
| 14 | Chaos Space Marine (2002 codex; 15 in the 1999 codex) | 4 4 4 4 1 4 1 9 3+ | 5-20 |
| 15 | Space Marine | 4 4 4 4 1 4 1 8 3+ | 5-10 |
| 16 | Genestealer | 6 0 4 4 1 6 2 10 6+ | 6-12 |
| 17 | Grey Hunter (Space Wolves) | 4 4 4 4 1 4 1 8 3+ | 6-10 |
| 18 | Necron Warrior | 4 4 4 4 1 2 1 10 3+ | 10-20 |
| 25 | Grey Knight | 5 4 4 4 1 4 1 8 3+ | 5-10 |

### Squad leader upgrade

| Army | Upgrade | Cost | What it gives |
|---|---|---|---|
| Space Marines | Sergeant with Terminator Honours | +15 | +1 Attack, Leadership 9, armoury access |
| Orks | Nob | +11 (9 to 22 by mob type) | +1 Strength, Wound, Initiative and Attack, armoury access |
| Eldar | Exarch | +11 to +20 | +1 WS, BS, Initiative and Attack, 3+ save; then weapons and powers |
| Inquisition | Stormtrooper Veteran | +10 | +1 Attack, armoury access |
| Grey Knights | Justicar | +25 | +1 Attack, +1 Leadership, armoury access |
| Imperial Guard | Veteran Sergeant | +6 (2003), +10 (1999) | +1 Attack, +1 Leadership, armoury access |
| Chaos Space Marines | Aspiring Champion | +13 (2002), +15 (1999) | +1 Attack, Leadership 10, armoury access |
| Dark Eldar | Sybarite | +6 | +1 Attack, armoury access |
| Witch Hunters | Veteran Sister Superior | +14 | +1 Attack, +1 Leadership, armoury access, one Faith Point for the army |
| Tau Empire | Shas'ui | +10 | +1 Attack, +1 Leadership, wargear list access |
| Necrons, Tyranids | none | | Squads are uniform |

### Special and heavy weapons per squad

| Army | Allowance |
|---|---|
| Space Marines | 1 special and 1 heavy in a line squad; 4 heavy in a fire support squad |
| Orks | Up to 3 per mob (big shoota +8, rokkit +5, burna +6) |
| Eldar | Guardians: 1 heavy weapon platform, or 2 specials in a storm squad. Aspect squads: none, the Exarch carries the upgrade |
| Inquisition | 2 specials per stormtrooper squad |
| Imperial Guard | 1 special and 1 two-man heavy weapon team per squad of 10 |
| Chaos Space Marines | 1 special and 1 heavy, or 2 specials |
| Dark Eldar | 2 specials and 2 heavy in a squad of 10-20; 1 and 1 in a Raider squad |
| Witch Hunters | 2 specials, or 1 special and 1 heavy flamer |
| Space Wolves | Grey Hunters: 1 special, plus up to 2 close combat upgrades and 2 plasma pistols |
| Tau Empire | None in the squad; the leader may add a markerlight |
| Necrons, Tyranids | None for basic troops; Tyranid Warriors 1 heavy per brood |

So a shell is not only "5-10 models with a sergeant". Each army has its own
version of the same three decisions: how the leader is bought, how many special
weapons the squad gets, and what the whole squad can add. A converted unit keeps
its own army's version.
