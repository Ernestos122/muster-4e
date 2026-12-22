MUSTER_DATA("guide",
{
 "guide": {
  "title": "Learn to play",
  "edition": "Warhammer 40,000 4th edition",
  "intro": "A game is two armies, a table with terrain, and six game turns. In each game turn both players take a player turn, and every player turn runs the same three phases in the same order: move, shoot, assault. Read the path once, then keep the turn tracker open at the table."
 },
 "parts": [
  {
   "id": "before",
   "title": "Before the battle",
   "blurb": "Done once. Half an hour the first time, ten minutes after that.",
   "steps": [
    {
     "id": "forces",
     "title": "Agree a size and pick armies",
     "do": "Agree a points limit, then each pick an army from one army list up to that limit.",
     "detail": [
      "1,500 points is the standard game. Every unit belongs to one of five categories - HQ, Elites, Troops, Fast Attack, Heavy Support.",
      "The standard chart needs 1 HQ and 2 Troops, and allows up to 2 HQ, 6 Troops and 3 each of Elites, Fast Attack and Heavy Support.",
      "A dedicated transport comes with its unit and uses no slot of its own."
     ],
     "first_game": "Play Combat Patrol - at most 400 points, one Troops choice required, no model with more than 2 Wounds and no heavy tanks. It is meant for a 4' x 4' table and about forty minutes.",
     "rules": [
      "battle.choose-forces",
      "battle.force-organisation",
      "core.points-values",
      "patrol.overview",
      "patrol.army-limitations"
     ],
     "builder": true
    },
    {
     "id": "table",
     "title": "Set up the table",
     "do": "Cover about a quarter of the table with terrain and agree what each piece is.",
     "detail": [
      "Aim for a mix - some terrain that blocks line of sight and gives cover, some that only gives cover, some that only blocks sight.",
      "Agree for each piece whether it is clear, difficult or impassable, and for Area Terrain its height (Size 1 to 3). Settling this now avoids every argument later.",
      "If one player set up the terrain, the other picks the table edge or quarter."
     ],
     "rules": [
      "battle.terrain",
      "movement.terrain",
      "movement.area-terrain",
      "core.model-height"
     ]
    },
    {
     "id": "mission",
     "title": "Choose the mission",
     "do": "Pick one of the five standard missions and a level, by agreement or by dice.",
     "detail": [
      "The level decides how many extra rules are in play. Alpha uses none; Gamma adds Infiltrate, Deep Strike, Dusk & Dawn and Victory Points; Omega adds Escalation, Concealment and Random Game Length as well.",
      "To let the dice decide who picks, each player rolls dice equal to his army's Strategy Rating and keeps the highest."
     ],
     "first_game": "In Combat Patrol the mission is fixed - destroy the other patrol while keeping your own losses down; the higher Victory Points total wins. In a standard game, start at Alpha level.",
     "rules": [
      "battle.missions",
      "battle.strategy-ratings",
      "battle.mission-special-rules",
      "patrol.mission"
     ]
    },
    {
     "id": "deploy",
     "title": "Deploy the armies",
     "do": "Take turns placing one unit at a time inside your deployment zone, in a fixed order.",
     "detail": [
      "The order is Heavy Support, then Troops, Elites, HQ and last Fast Attack. The mission says where the zones are and who places first.",
      "A unit may start inside a transport it is allowed to ride in, and an independent character may start joined to a unit.",
      "Infiltrators go down after everything else."
     ],
     "rules": [
      "battle.deployment",
      "battle.chart-choices",
      "usr.infiltrate",
      "usr.scouts"
     ]
    },
    {
     "id": "first-turn",
     "title": "Roll for the first turn",
     "do": "Both players roll a D6. The higher roller chooses to go first or second.",
     "detail": [
      "A game turn is one player turn for each side. Most games last six game turns."
     ],
     "rules": [
      "core.first-turn",
      "core.turn"
     ]
    }
   ]
  },
  {
   "id": "turn",
   "title": "Your turn",
   "blurb": "Three phases, always in this order. Your opponent only rolls saves, fights back in close combat and takes morale checks.",
   "phases": [
    {
     "id": "start",
     "title": "Start of your turn",
     "colour": "start",
     "steps": [
      {
       "id": "start-tests",
       "title": "Regroup, reserves, lone survivors",
       "do": "Deal with anything that happens before you move.",
       "detail": [
        "Each of your units that is falling back tests to regroup if it is allowed to - at least half strength, no enemy within 6\", in coherency. If it fails or may not test, it falls back another 2D6\".",
        "A unit reduced to its last model takes a Leadership test or falls back.",
        "If the mission uses Reserves, roll for units that have not arrived yet."
       ],
       "rules": [
        "morale.regroup",
        "morale.fall-back",
        "morale.last-man-standing",
        "battle.mission-special-rules"
       ]
      }
     ]
    },
    {
     "id": "movement",
     "title": "Movement phase",
     "colour": "move",
     "steps": [
      {
       "id": "move",
       "title": "Move your units",
       "do": "Move any, all or none of your units, one unit at a time. Infantry move up to 6\".",
       "detail": [
        "Finish one unit before you start the next.",
        "No model may move within 1\" of an enemy model in this phase. Contact is only made by charging in the Assault phase.",
        "Remember which units moved - it decides what they can fire. If one model in a unit moves, the whole unit counts as having moved."
       ],
       "rules": [
        "movement.summary",
        "movement.distance",
        "shooting.moving-and-shooting"
       ]
      },
      {
       "id": "terrain",
       "title": "Test for terrain",
       "do": "A unit moving into, through or out of difficult terrain rolls 2D6 and may move up to the higher dice in inches.",
       "detail": [
        "Once the dice are rolled the unit counts as having moved, even if you then leave it where it is.",
        "In dangerous terrain roll a D6 for every model moving through it. Each 1 is a wound with no save of any kind."
       ],
       "rules": [
        "movement.difficult-terrain",
        "movement.dangerous-terrain",
        "movement.up-and-down"
       ]
      },
      {
       "id": "coherency",
       "title": "Keep units together",
       "do": "End each unit's move with no more than 2\" between one model and the next.",
       "detail": [
        "An independent character joins a unit by moving within 2\" of it and saying so, and leaves by moving out of coherency. This only happens in the Movement phase.",
        "Passengers get in or out of a transport in this phase too, never both by choice in the same player turn."
       ],
       "rules": [
        "movement.coherency",
        "characters.joining",
        "vehicles.embarking"
       ]
      },
      {
       "id": "other-movers",
       "title": "Things that move differently",
       "do": "Bikes, jump infantry, monstrous creatures and vehicles follow the same sequence with their own distances.",
       "detail": [
        "Most vehicles move up to 12\", fast vehicles up to 24\". How far a vehicle moved limits how many weapons it fires.",
        "A tank may drive straight at an enemy unit to force a Morale check (Tank Shock)."
       ],
       "rules": [
        "unit-types.bikes",
        "unit-types.jump-infantry",
        "unit-types.monstrous-creatures",
        "vehicles.movement",
        "vehicles.tank-shock"
       ]
      }
     ]
    },
    {
     "id": "shooting",
     "title": "Shooting phase",
     "colour": "shoot",
     "blurb": "Repeat these steps for each unit that shoots, finishing one unit before starting the next.",
     "steps": [
      {
       "id": "target",
       "title": "Pick a unit and its target",
       "do": "The whole unit fires at one enemy unit. Shooting the closest enemy is free; anything else needs a Leadership test.",
       "detail": [
        "Choose the target before you measure. If the Leadership test is failed, the unit fires at the closest enemy instead.",
        "A unit may declare it is hunting Large Targets - vehicles, artillery and monstrous creatures - and shoot the closest of those without a test.",
        "Units locked in close combat cannot shoot and cannot be shot at."
       ],
       "rules": [
        "shooting.unit-fire",
        "shooting.choose-target",
        "shooting.large-targets",
        "assault.shooting-and-combat"
       ]
      },
      {
       "id": "sight-range",
       "title": "Check line of sight and range",
       "do": "A model fires only if it can see the target unit and at least one target model is within its weapon's range.",
       "detail": [
        "You can see up to 6\" into Area Terrain and not through it. Vehicles and monstrous creatures block sight; ordinary infantry do not.",
        "Measure from each firer to the nearest model in the target unit. Firers out of range do not shoot."
       ],
       "rules": [
        "shooting.line-of-sight",
        "shooting.area-terrain",
        "shooting.range"
       ]
      },
      {
       "id": "weapons",
       "title": "Count the shots",
       "do": "The weapon's type and whether the unit moved decide how many shots it gets, and whether the unit can still charge this turn.",
       "detail": [
        "Rapid Fire: 2 shots up to 12\"; a unit that stayed still may instead fire 1 shot out to full range. No charge afterwards.",
        "Pistol: 1 shot up to 12\" if the model moved, 2 if it stayed still. It may charge after firing once.",
        "Assault: the listed shots at full range, moving or not, and it may still charge.",
        "Heavy: the listed shots at full range, but infantry that moved cannot fire it at all. No charge afterwards."
       ],
       "rules": [
        "weapons.types",
        "weapons.rapid-fire",
        "weapons.pistol",
        "weapons.assault",
        "weapons.heavy",
        "vehicles.shooting"
       ]
      },
      {
       "id": "hit",
       "title": "Roll to hit",
       "do": "Roll a D6 for each shot. The score needed is 7 minus the firer's Ballistic Skill.",
       "detail": [
        "BS 3 hits on 4+, BS 4 on 3+. A 1 always misses.",
        "Template weapons make no roll to hit - every model under the template is hit. Blast weapons roll to hit first, then place the marker."
       ],
       "rules": [
        "shooting.roll-to-hit",
        "weapons.blast",
        "weapons.template",
        "weapons.twin-linked"
       ]
      },
      {
       "id": "wound",
       "title": "Roll to wound",
       "do": "Roll a D6 for each hit, comparing the weapon's Strength with the target's Toughness.",
       "detail": [
        "Equal Strength and Toughness wounds on 4+. Each point of Strength above makes it one easier (down to 2+), each point below one harder (up to 6+). Strength four or more below Toughness cannot wound.",
        "Against a vehicle, roll D6 + Strength against its Armour Value - equal is a glancing hit, higher is a penetrating hit - then roll on the damage table."
       ],
       "rules": [
        "shooting.roll-to-wound",
        "vehicles.shooting-at-vehicles",
        "vehicles.armour-penetration",
        "vehicles.damage-tables"
       ]
      },
      {
       "id": "save",
       "title": "Take saves",
       "do": "The target's owner rolls a D6 for each wound and saves it on the model's Save or better, unless the weapon's AP beats the armour.",
       "detail": [
        "If the AP is equal to or lower than the armour save, there is no armour save (AP 3 ignores a 3+ save).",
        "Cover gives its own save that AP does not affect - 5+ in woods, 4+ in ruins or behind walls. An invulnerable save can always be taken.",
        "A model makes only one save per wound; its owner picks the best one."
       ],
       "rules": [
        "shooting.saves",
        "shooting.cover-saves",
        "shooting.invulnerable-saves",
        "shooting.one-save"
       ]
      },
      {
       "id": "casualties",
       "title": "Remove casualties",
       "do": "The owner of the target unit removes one model for each failed save, from among the models in range and in sight.",
       "detail": [
        "He may keep his sergeant and special weapons alive as long as other models can be removed.",
        "If the shooting caused at least as many wounds as the target has models, the shooter picks one model that must take a save.",
        "A wound from a weapon with Strength at least double the model's Toughness kills it outright, however many Wounds it has."
       ],
       "rules": [
        "shooting.remove-casualties",
        "shooting.torrent-of-fire",
        "shooting.multiple-wounds",
        "shooting.instant-death"
       ]
      },
      {
       "id": "shooting-morale",
       "title": "End of the phase - morale",
       "do": "Any unit that lost a quarter or more of its models to shooting this phase takes a Morale check.",
       "detail": [
        "A Morale check is 2D6 against Leadership, at -1 if the unit is below half its starting strength. Failed, it falls back 2D6\" toward its own table edge at once.",
        "A unit that took casualties from pinning weapons tests against being pinned."
       ],
       "rules": [
        "shooting.casualty-morale",
        "morale.morale-check",
        "morale.shooting-casualties",
        "morale.fall-back",
        "weapons.pinning"
       ]
      }
     ]
    },
    {
     "id": "assault",
     "title": "Assault phase",
     "colour": "assault",
     "blurb": "First move every charge, then fight each combat to the end, one after another. Both sides fight, whoever's turn it is.",
     "steps": [
      {
       "id": "charge",
       "title": "Declare and move charges",
       "do": "Any of your units within 6\" of an enemy may charge it, unless its shooting this turn rules that out.",
       "detail": [
        "A unit that shot may only charge the unit it shot at. Infantry that fired rapid fire or heavy weapons, or fired pistols twice, may not charge at all.",
        "Move the closest model into contact by the shortest route, then the rest, engaging as many enemy models as you can.",
        "If no model can reach, the charge does not happen."
       ],
       "rules": [
        "assault.sequence",
        "assault.declare-charges",
        "assault.move-chargers"
       ]
      },
      {
       "id": "who-fights",
       "title": "Work out who fights, and in what order",
       "do": "A model fights if it is in base contact with an enemy, or within 2\" of a friend who is. Models strike in Initiative order, highest first.",
       "detail": [
        "Equal Initiative strikes at the same time. A model killed before its turn to strike does not strike.",
        "Models charged while in cover strike first, at Initiative 10, in the first round. Chargers with frag grenades strike at Initiative 10 too, so both sides strike together."
       ],
       "rules": [
        "assault.who-fights",
        "assault.initiative",
        "assault.cover",
        "assault.grenades"
       ]
      },
      {
       "id": "attacks",
       "title": "Roll attacks - hit, wound, save",
       "do": "Each fighting model makes the Attacks on its profile, +1 if it charged this turn, +1 if it has two one-handed weapons.",
       "detail": [
        "To hit, compare Weapon Skills - 3+ if yours is higher, 4+ if the enemy's is equal or up to double yours, 5+ beyond that.",
        "To wound, compare the attacker's own Strength with the enemy's Toughness, exactly as in shooting.",
        "Armour saves are taken as normal. There are no cover saves in close combat. Power weapons ignore armour saves."
       ],
       "rules": [
        "assault.attacks",
        "assault.two-weapons",
        "assault.to-hit",
        "assault.to-wound",
        "assault.saves",
        "assault.special-attacks",
        "assault.casualties"
       ]
      },
      {
       "id": "result",
       "title": "Find the winner",
       "do": "The side that caused more unsaved wounds wins the combat. Equal wounds is a draw and the fight goes on next turn.",
       "detail": [
        "Every unit on the losing side takes a Morale check, with a penalty if it is outnumbered - -1, or -2, -3, -4 at two, three or four to one.",
        "Pass, and the combat continues in the next Assault phase."
       ],
       "rules": [
        "assault.results",
        "assault.loser-morale",
        "morale.outnumbering",
        "morale.no-retreat",
        "assault.multiple-combats"
       ]
      },
      {
       "id": "aftermath",
       "title": "Run them down, consolidate, pile in",
       "do": "If the loser breaks, both sides roll a D6 and add Initiative. If the winner's total is equal or higher, the fleeing unit is destroyed.",
       "detail": [
        "If it gets away it falls back 2D6\". The winners may then consolidate up to 3\" (D6\" if they wiped the enemy out).",
        "At the end of the phase, models locked in a combat that goes on move up to 6\" to get into the fight."
       ],
       "rules": [
        "assault.sweeping-advance",
        "morale.fall-back",
        "assault.consolidation",
        "assault.pile-in"
       ]
      }
     ]
    }
   ]
  },
  {
   "id": "end",
   "title": "Ending the game",
   "blurb": "After six game turns, see who holds the objective.",
   "steps": [
    {
     "id": "game-end",
     "title": "Stop after turn six",
     "do": "The game ends when both players have finished their sixth turn, unless the mission says otherwise.",
     "detail": [
      "Omega level missions can run longer on a dice roll."
     ],
     "rules": [
      "core.first-turn",
      "battle.missions"
     ]
    },
    {
     "id": "scoring",
     "title": "Count scoring units",
     "do": "Only scoring units hold objectives - broadly, units still at half strength or more and vehicles that can still move.",
     "detail": [
      "Dedicated transports and independent characters never score. A unit that is falling back at the end gives the enemy its full points."
     ],
     "rules": [
      "battle.scoring-units"
     ]
    },
    {
     "id": "winner",
     "title": "Work out the winner",
     "do": "At Alpha level the mission's own condition decides it - most table quarters, most loot counters, most scoring units left and so on.",
     "detail": [
      "At Gamma and Omega level add up Victory Points for enemy units destroyed or damaged and for the objective. A difference of up to a tenth of the points limit is a draw."
     ],
     "rules": [
      "battle.missions",
      "battle.victory-points"
     ]
    }
   ]
  }
 ],
 "example": {
  "title": "A first exchange, roll by roll",
  "intro": "Ten Space Marines with bolters face a mob of twenty Ork Slugga Boyz across open ground, 16\" apart. It is the Space Marine player's turn. The scores come from the profiles below.",
  "sides": [
   {
    "list": "space-marines",
    "unit": "tactical-squad",
    "profile": "Space Marine",
    "name": "Space Marine",
    "models": 10,
    "weapon": "bolter",
    "WS": 4,
    "BS": 4,
    "S": 4,
    "T": 4,
    "I": 4,
    "A": 1,
    "Ld": 8,
    "Sv": 3
   },
   {
    "list": "orks",
    "unit": "slugga-boyz",
    "profile": "Boyz",
    "name": "Ork Boy",
    "models": 20,
    "weapon": "slugga",
    "WS": 4,
    "BS": 2,
    "S": 3,
    "T": 4,
    "I": 2,
    "A": 2,
    "Ld": 7,
    "Sv": 6
   }
  ],
  "weapons": {
   "bolter": {
    "list": "space-marines",
    "name": "Boltgun",
    "range": 24,
    "S": 4,
    "AP": 5,
    "type": "Rapid Fire"
   },
   "slugga": {
    "list": "orks",
    "name": "Slugga",
    "range": 12,
    "S": 4,
    "AP": 6,
    "type": "Pistol"
   }
  },
  "beats": [
   {
    "title": "Space Marine turn - move",
    "text": "The Marines advance 6\" in the open. The Orks are now 10\" away, inside the 12\" at which a boltgun fires twice.",
    "rules": [
     "movement.distance",
     "weapons.rapid-fire"
    ]
   },
   {
    "title": "Space Marine turn - shoot",
    "text": "The Orks are the closest enemy, so no Leadership test is needed. Ten boltguns fire twice each.",
    "roll": {
     "kind": "shoot",
     "by": 0,
     "at": 1,
     "weapon": "bolter",
     "shots": 20,
     "dice": 20,
     "hit": 3,
     "wound": 4,
     "save": null,
     "why": [
      "Space Marine BS 4: hits on 3+",
      "Boltgun Strength 4 against Toughness 4: wounds on 4+",
      "AP 5 against a 6+ save: no armour save"
     ],
     "saver": "Ork Boy",
     "average": 6.7
    },
    "after": "A mob of twenty that loses five or more has lost a quarter, so it takes a Morale check on Leadership 7 at the end of the phase. Orks then apply their own Mob Rule, which is how army rules sit on top of the core game.",
    "rules": [
     "shooting.roll-to-hit",
     "shooting.roll-to-wound",
     "shooting.saves",
     "shooting.casualty-morale"
    ],
    "army_rule": {
     "list": "orks",
     "id": "ork.mob-rule",
     "title": "Ork Mob Rule (mob size check)",
     "summary": "When an Ork mob fails a Morale check or Pinning test, roll 2D6. If the result is no more than the number of Orks left in the mob, the test counts as passed."
    }
   },
   {
    "title": "Space Marine turn - assault",
    "text": "Boltguns are rapid fire weapons, so the Marines may not charge after firing them. Their turn ends.",
    "rules": [
     "assault.declare-charges"
    ]
   },
   {
    "title": "Ork turn - move and shoot",
    "text": "Say thirteen Orks are left. They move 6\" and are now 4\" away. A slugga is a pistol - one shot each after moving, and the mob may still charge.",
    "roll": {
     "kind": "shoot",
     "by": 1,
     "at": 0,
     "weapon": "slugga",
     "shots": 13,
     "dice": 13,
     "hit": 5,
     "wound": 4,
     "save": 3,
     "why": [
      "Ork Boy BS 2: hits on 5+",
      "Slugga Strength 4 against Toughness 4: wounds on 4+",
      "AP 6 against a 3+ save: saved on 3+"
     ],
     "saver": "Space Marine",
     "average": 0.7
    },
    "rules": [
     "weapons.pistol",
     "shooting.saves"
    ]
   },
   {
    "title": "Ork turn - charge",
    "text": "The Orks are within 6\" and charge. Each Ork has 2 Attacks, +1 for charging, +1 for slugga and choppa together - four each. Marines have Initiative 4 against the Orks' 2, so the Marines strike first, with 1 Attack each - unless the Orks' Waaagh roll below doubles their Initiative to 4, when both sides strike together.",
    "roll": {
     "kind": "fight",
     "by": 0,
     "at": 1,
     "attacks": 10,
     "dice": 10,
     "hit": 4,
     "wound": 4,
     "save": 6,
     "why": [
      "WS 4 against WS 4: hits on 4+",
      "Strength 4 against Toughness 4: wounds on 4+",
      "Ork Boy save 6+"
     ],
     "saver": "Ork Boy",
     "average": 2.1
    },
    "rules": [
     "assault.initiative",
     "assault.attacks",
     "assault.to-hit"
    ],
    "army_rule": {
     "list": "orks",
     "id": "ork.power-of-the-waaagh",
     "title": "The Power of the Waaagh!",
     "summary": "When an Ork mob charges, roll 2D6 at the start of the Assault phase. If the result is no more than the number of Orks in the mob, every Ork in it doubles his Initiative for that Assault phase."
    }
   },
   {
    "title": "Ork turn - the Orks strike back",
    "text": "Say eleven Orks survive to strike - forty-four attacks. A choppa is a heavy close combat weapon, so the Marines' save can be no better than 4+.",
    "roll": {
     "kind": "fight",
     "by": 1,
     "at": 0,
     "attacks": 44,
     "save_cap": 4,
     "dice": 44,
     "hit": 4,
     "wound": 5,
     "save": 4,
     "why": [
      "WS 4 against WS 4: hits on 4+",
      "Strength 3 against Toughness 4: wounds on 5+",
      "Space Marine save 3+, limited to 4+ by the weapon"
     ],
     "saver": "Space Marine",
     "average": 3.7
    },
    "after": "Whoever caused more unsaved wounds wins. The loser takes a Morale check - if the Marines lost and are outnumbered they test at a penalty. If a unit breaks, both roll a D6 and add Initiative to see whether it is run down.",
    "rules": [
     "assault.special-attacks",
     "assault.results",
     "assault.loser-morale",
     "morale.outnumbering",
     "assault.sweeping-advance"
    ]
   }
  ]
 }
}
);
