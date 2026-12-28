#!/usr/bin/env python3
"""Draft a converted army list from the 11th edition data (plan phase E).

  python3 tools/convert_modern.py bok/conversion/armies/space-marines.yaml [--force]

Reads the Wahapedia export in cache/wahapedia-11e/ (tools/modern_fit.py fetch), the tables in
bok/conversion/ and the army file, and writes bok/factions/<list>/. Datasheets with a period entry
(same name, or listed under period_matches) are not converted. The output is a draft: once reviewed it
is the source like any other list, so the script refuses to overwrite an existing folder without
--force. Judgement calls belong in the army file, so a redraft keeps them.

Army file keys: list, name, family, parent, also_uses, army_defaults, points_army, faction, sources,
skip_roles, skip_units, period_matches; army_rules (added to every non-vehicle unit), stat_floor (minimum
stats), stats (set on every non-vehicle profile; null removes), aliases (11th weapon name: period item),
melee ([name part, item] pairs tried before the core ones); units: per datasheet slot, unit_type,
rules, unit_rules, add_equipment, stats, set (unit fields), army_rules: false, options, options_done, kept,
notes, calls. class_limits overrides points.yaml class_limits for the army.
"""
import collections, glob, html, json, os, re, statistics, sys
import yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modern_fit import ROOT, rd, norm, num, converted

CONV = os.path.join(ROOT, "bok", "conversion")
T = {k: yaml.safe_load(open(os.path.join(CONV, k + ".yaml"), encoding="utf-8")) for k in ("statlines", "weapons", "vehicles", "points")}
MELEE_CORE = [("chainfist", "chainfist"), ("thunder hammer", "thunder-hammer"), ("lightning claw", "lightning-claw"),
              ("power fist", "power-fist"), ("gauntlet", "power-fist"), ("force", "force-weapon")]
CORE_RULES = {"Infiltrators": "usr.infiltrate", "Scouts": "usr.scouts", "Stealth": "usr.stealth",
              "Fights First": "usr.counter-attack", "Leader": "characters.types", "Lone Operative": "characters.types"}
DROPPED_CORE = {"Deadly Demise", "Damaged", "Support", "Hover", "Firing Deck", "Super-heavy Walker"}


def look(table, v):
    """value from a table keyed by '4', '7+', '1-3' or '2+' (a roll)"""
    if isinstance(table, (int, str)) or table is None: return table
    s = str(v).strip()
    if s in table: return table[s]
    n = num(s)
    for k, out in table.items():
        m = re.fullmatch(r"(\d+)-(\d+)", str(k))
        if m and n is not None and int(m[1]) <= n <= int(m[2]): return out
        m = re.fullmatch(r"(\d+)\+", str(k))
        if m and n is not None and n >= int(m[1]) and not s.endswith("+"): return out
    return None


def role_val(table, v, role):
    if isinstance(table, dict) and role in table: return look(table[role], v)       # tables keyed by role first (W, A, Ld)
    out = look(table, v)
    return out.get(role, out.get("trooper")) if isinstance(out, dict) else out


def option_short(t):
    """an 11th edition option line reduced to who, what and the choices (item names only, no rule wording)"""
    t = text(t); items = lambda x: " | ".join(re.sub(r"^\d+\s+", "", i.strip(" .")) for i in re.split(r";|, | or | and ", re.sub(r"\(.*?\)", "", x)) if i.strip(" ."))
    m = re.match(r"(?:For every (\d+) models in this unit, )?(?:up to )?(.*?)\s+can (?:each )?(?:have (?:its|their) (.+?) replaced with|be equipped with)(?: one of the following)?:?\s*(.+)$", t, re.I)
    if not m or t.lower().startswith("if "): return "not parsed: " + (", ".join(sorted(set(re.findall(r"\b1 ([A-Z][\w’'-]+(?: [A-Z][\w’'-]+){0,3})", t)))) or t[:80])
    per, who, old, new = m.groups()
    who = re.sub(r"^(?:The|This|Any number of|All|1|\d+)\s+", "", who).replace(" model's", "").replace(" models'", "").replace(" models", "").replace(" model", "")
    return (f"per {per}: " if per else "") + f"{who}: " + (f"{items(old)} -> " if old else "+ ") + items(new)


MELEE_PRICE = {"close-combat-weapon": 0, "power-weapon": 10, "force-weapon": 10, "power-fist": 15, "lightning-claw": 15, "thunder-hammer": 20, "chainfist": 20}


def item_price(i, P, new_weapons):
    """period median price of the item; otherwise the loadout table in unit-skeleton.md by its 4th edition profile"""
    if i in P.price: return P.price[i]
    if i in MELEE_PRICE: return MELEE_PRICE[i]
    w = new_weapons.get(i)
    if not w: return 0                                              # basic period kit with no option price (bolter, bolt pistol)
    m = (w.get("modes") or [w])[0]; t = str(m.get("type", "")); S = m["S"] if isinstance(m.get("S"), int) else 4
    ap = m["AP"] if isinstance(m.get("AP"), int) else 7; tr = m.get("traits", [])
    if t.startswith("Heavy") or t.startswith("Ordnance"): return 15 if S >= 8 else 10
    if m.get("range") == "Template" or ap <= 3 or S >= 6 or "weapons.melta" in tr: return 10
    return 0


def encode_option(t, item_of, price, n):
    """one 11th edition option line -> an option in the 4th edition option model, or None"""
    t = text(t).rstrip(".")
    if t.lower().startswith("if "): return None
    m = re.match(r"(?:For every (\d+) models in this unit, )?(?:up to (\d+) )?(.*?)\s*can (?:each )?(?:have (?:its|their) (.+?) replaced with|be replaced with|be equipped with) (?:one of the following:?\s*)?(.+)$", t, re.I)
    if not m: return None
    per, upto, who_t, old, new = m.groups()
    mm = re.match(r"(.+?)(?:’s|'s) (.+)$", who_t or "")                  # "This model's X", "1 Paladin's X" can be replaced
    if mm and not old: old, who_t = mm[2], mm[1]
    who_t = re.sub(r"\s+(?:model\s+)?equipped with .*$", "", who_t or "")   # "1 model equipped with a bolt rifle" -> "1 model"
    w = re.sub(r"^The ", "", who_t or "").strip()
    w = re.sub(r"^One ", "1 ", w)                                       # "One Celestian Insidiant" -> 1 named model
    if re.match(r"(This model|This unit|All (?:\S+ )*models in this unit|All models)$", w, re.I): w = "This model"
    w = re.sub(r" models?$", "", w) if w != "This model" else w
    if per: who = {"per_models": int(per), "models": int(upto or re.match(r"(\d*)", w)[1] or 1)}
    elif w == "This model": who = "all"
    elif re.match(r"Any number of", w, re.I): who = "any"
    elif re.match(r"\d+$", w): who = {"models": int(w)}
    else: who = {"named": re.sub(r"^\d+\s+", "", w)}
    def items(x):                    # whole name first ("Knives and Fists"), then its parts
        x = re.sub(r"\(.*?\)", "", x).strip(" .")
        i = item_of(x)
        if i: return [i]
        parts = [p for p in re.split(r",| and ", x) if p.strip()]
        found = [i for i in (item_of(p) for p in parts) if i]
        return found if len(parts) > 1 and len(found) == len(parts) else []   # a choice is encoded whole or not at all
    gives = items(old) if old else []
    choices = []
    for c in new.split(";"):
        its = items(c)
        if not its: continue
        pts = max(0, sum(price(i) for i in its) - (sum(price(g) for g in gives) if gives else 0))
        if not old: pts = max(pts, 5)                                 # an added weapon is never free (period lists)
        choices.append({"items": its, "points": pts} if len(its) > 1 else {"item": its[0], "points": pts})
    if not choices: return None
    o = {"id": n, "kind": "swap" if old else "add", "who": who}
    if gives: o["gives_up"] = gives
    o["choices"] = choices
    if who == "all": o["points_basis"] = "per_model"
    return o


def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("\u2019", "").replace("'", "")).strip("-")
def text(h): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"</li>\s*<li>", "; ", h or "")))).strip()


class Period:
    """weapons, items and option prices of the army's period lists"""
    def __init__(self, family, own, chain):
        lists = yaml.safe_load(open(os.path.join(ROOT, "bok", "lists.yaml"), encoding="utf-8"))["lists"]
        self.weapon, self.item, self.profile, prices = {}, {}, {}, collections.defaultdict(list)
        for lid, meta in lists.items():
            if meta["family"] != family or lid == own: continue      # never the converted list itself
            fd = os.path.join(ROOT, "bok", "factions", lid)
            if lid not in chain: wp = {}           # items must be defined in the parent chain; other lists give prices only
            else: wp = yaml.safe_load(open(os.path.join(fd, "weapons.yaml"), encoding="utf-8")) if os.path.exists(os.path.join(fd, "weapons.yaml")) else {}
            for sec in ("ranged", "ordnance", "close_combat"):
                for w in (wp or {}).get(sec) or []:
                    if isinstance(w, dict) and w.get("id"):
                        self.weapon.setdefault(norm(w.get("name") or w.get("core") or w["id"], True), w["id"])
                        for md in w.get("modes") or [w]:
                            nm = w.get("name", w["id"]) + (" " + md["name"] if md is not w and md.get("name") else "")
                            self.profile.setdefault(norm(nm, True), dict(md, traits=md.get("traits", w.get("traits", []))))
            for f in ("wargear.yaml", "armoury.yaml"):
                p = os.path.join(fd, f)
                if not os.path.exists(p) or lid not in chain: continue
                for m in re.finditer(r"\{id: ([a-z0-9-]+), name: ([^,}]+)", open(p, encoding="utf-8").read()):
                    self.item.setdefault(norm(m[2], True), m[1])
            for f in glob.glob(os.path.join(fd, "units-*.yaml")) if not converted(lid) else []:   # prices from print only
                for u in (yaml.safe_load(open(f, encoding="utf-8")) or {}).get("units") or []:
                    for o in u.get("options") or []:
                        if not isinstance(o, dict): continue
                        for c in o.get("choices") or []:
                            if isinstance(c, dict) and isinstance(c.get("points"), int) and c.get("item"): prices[c["item"]].append(c["points"])
                        if len(o.get("takes") or []) == 1 and isinstance(o.get("points"), int): prices[o["takes"][0]].append(o["points"])
        self.price = {k: int(statistics.median(v)) for k, v in prices.items()}


def convert_weapon(rows, P):
    """an 11th edition weapon (one row per mode) -> a 4th edition profile from weapons.yaml"""
    W = T["weapons"]; modes = []
    for g in rows:
        kw = g["description"].lower(); s11 = num(g["S"]) or 0; d = g["D"]
        rng = num(g["range"]) or 0
        s4 = look(W["S"], s11); s4 = s11 if s4 == "same" else s4
        ap = look(W["AP"], g["AP"].replace("\u2212", "-").strip() or "0")
        if isinstance(ap, dict):
            ap = next((v for k, v in ap.items() if (k.startswith("S") and look({k[1:]: 1}, s11)) or (k.startswith("D") and look({k[1:]: 1}, num(d) or 1))), list(ap.values())[-1])
        shots = look(W["type"]["shots"], g["A"].replace(" ", "")) or 1
        traits = []
        if "torrent" in kw and rng <= 12: kind, rng, shots = "Assault", "Template", 1
        elif "rapid fire" in kw: kind = "Rapid Fire"
        elif "pistol" in kw or "close-quarters" in kw: kind = "Pistol"
        elif "heavy" in kw or rng >= 36: kind = "Heavy"
        else: kind = "Assault"
        if shots in ("Blast", "Large Blast") or "blast" in kw:
            traits.append("weapons.large-blast" if shots == "Large Blast" else "weapons.blast"); shots = 1
        for k, t in (("melta", "weapons.melta"), ("twin-linked", "weapons.twin-linked"), ("hazardous", "weapons.gets-hot"),
                     ("indirect fire", "weapons.barrage"), ("devastating wounds", "weapons.rending"), ("lance", "weapons.lance")):
            if k in kw and t not in traits: traits.append(t)
        if "precision" in kw and "sniper" in g["name"].lower(): traits.append("weapons.sniper")
        if "torrent" in kw: traits = [t for t in traits if t not in ("weapons.blast", "weapons.large-blast")]
        typ = kind if kind in ("Rapid Fire", "Pistol") else f"{kind} {shots}"
        fam = next((v for k, v in W["families"].items() if k != "rule" and re.search(k, g["name"].lower())), None)
        fk = "Blast" if "blast" in kw and fam and "Blast" in fam else kind
        fp = P.profile.get(norm(fam.get(fk, ""), True)) if fam else None
        if fp and not isinstance(fp.get("S"), int):            # S X (sniper): keep it, AP may improve one step
            apn = lambda x: 7 if x in ("-", None) else int(x)
            s4, ap = fp["S"], max(apn(fp.get("AP")) - (1 if apn(ap) < apn(fp.get("AP")) else 0), 1)
            traits = list(dict.fromkeys(fp.get("traits", []) + traits)); family_note = f"family {fam.get(fk)}"
        elif fp:
            apn = lambda x: 7 if x in ("-", None) else int(x)
            fS, fAP = fp["S"], apn(fp.get("AP"))
            if apn(ap) < fAP: s4, ap = fS, fAP - 1
            elif isinstance(s4, int) and s4 > fS: s4, ap = fS + 1, fAP
            else: s4, ap = fS, fAP
            traits = list(dict.fromkeys([t for t in fp.get("traits", []) if t != "weapons.twin-linked"] + traits))
            family_note = f"family {fam.get(fk)}"
        else: family_note = None
        m = {"name": g["name"].split(" - ", 1)[1] if " - " in g["name"] else ("Standard" if len(rows) > 1 else None), "range": rng, "S": s4, "AP": ap if ap != 7 else "-", "type": typ}
        if traits: m["traits"] = traits
        if family_note: m["family"] = family_note
        m["from_11th"] = f"{g['range']} A{g['A']} S{g['S']} AP{g['AP']} D{d}" + (f" [{g['description']}]" if g["description"] else "")
        modes.append({k: v for k, v in m.items() if v is not None})
    base = rows[0]["name"].split(" - ")[0].strip()
    w = {"id": slug(base), "name": base, "converted": True}
    if len(modes) == 1: w.update(modes[0])
    else: w["modes"] = modes
    return w


def melee_id(g, extra=()):
    n = g["name"].lower()
    for k, i in list(extra) + MELEE_CORE:   # the army file's melee: pairs first
        if k in n: return i
    if "psychic" in g["description"].lower(): return "force-weapon"
    ap = num(g["AP"].replace("-", "")) or 0
    return "power-weapon" if ap >= 2 else "close-combat-weapon"


def main(army_file, force):
    A = yaml.safe_load(open(army_file, encoding="utf-8"))
    out_dir = os.path.join(ROOT, "bok", "factions", A["list"])
    if os.path.exists(out_dir) and not force: sys.exit(f"{out_dir} exists: it is the reviewed source now. Use --force to redraft.")
    src = {r["id"]: r["name"] for r in rd("Source")}
    ds = [r for r in rd("Datasheets") if r["faction_id"] == A["faction"] and src.get(r["source_id"]) in A["sources"] and r["virtual"] != "true"]
    tabs = {}
    for t in ("Datasheets_models", "Datasheets_wargear", "Datasheets_keywords", "Datasheets_models_cost", "Datasheets_unit_composition", "Datasheets_options", "Datasheets_abilities"):
        d = collections.defaultdict(list)
        for r in rd(t):
            if t == "Datasheets_wargear":   # the export has en dashes and apostrophes as U+FFFD
                r["name"] = re.sub(r" [\u2013\ufffd] ", " - ", r["name"]).replace("\ufffd", "'")
            d[r["datasheet_id"]].append(r)
        tabs[t] = d
    abil = {r["id"]: r["name"] for r in rd("Abilities")}
    matches = {l.split("\t")[3]: l.split("\t")[2] for l in open(os.path.join(ROOT, "cache", "wahapedia-11e", "matches.tsv"), encoding="utf-8") if l.split("\t")[0] == A["faction"]}
    fac_of = lambda l: (yaml.safe_load(open(os.path.join(ROOT, "bok", "factions", l, "faction.yaml"), encoding="utf-8")) or {}).get("faction") or {}
    uses = [(x, None) if isinstance(x, str) else next(iter(x.items())) for x in A.get("also_uses") or []]   # "list" or {list: [unit ids]}
    chain, todo = [], [A.get("parent")] + [l for l, _ in uses]   # weapons and items come from the parent chain and the also_uses lists
    while todo:
        cur = todo.pop(0)
        if cur and cur not in chain: chain.append(cur); todo.append(fac_of(cur).get("parent"))
    borrowed = {u["name"]: l for l, only in uses for f in glob.glob(os.path.join(ROOT, "bok", "factions", l, "units-*.yaml"))
                + glob.glob(os.path.join(ROOT, "bok", "factions", l, "transports.yaml")) for u in (yaml.safe_load(open(f, encoding="utf-8")) or {}).get("units") or [] if only is None or u["id"] in only}
    P = Period(A["family"], A["list"], chain); SL = T["statlines"]; dfl = SL["army_defaults"][A["army_defaults"]]
    for k, v in (A.get("aliases") or {}).items(): P.weapon[norm(k, True)] = v          # 11th name -> period item (boltgun -> bolter)
    ratio = dict(T["points"]["ratio"]["all"]); ratio.update(T["points"]["ratio"].get(A["points_army"]) or {})
    over = A.get("units") or {}
    new_weapons, units, skipped, seen = {}, collections.defaultdict(list), [], set()
    for r in sorted(ds, key=lambda r: r["name"]):
        name = r["name"]; did = r["id"]
        if name in seen: continue
        seen.add(name)
        if r["role"] in A["skip_roles"]: skipped.append(f"{name} ({r['role']}: out of scope)"); continue
        if name in (A.get("skip_units") or {}): skipped.append(f"{name} ({A['skip_units'][name]})"); continue
        if name in A["period_matches"]: skipped.append(f"{name} (uses period entry {A['period_matches'][name]})"); continue
        if matches.get(name) == "exact": skipped.append(f"{name} (same name in a period list)"); continue
        if name in borrowed: skipped.append(f"{name} (converted in {borrowed[name]})"); continue
        o = over.get(name) or {}
        kws = {k["keyword"].lower() for k in tabs["Datasheets_keywords"][did]}
        role = "character" if "character" in kws else "monster" if "monster" in kws else "trooper"
        gear = tabs["Datasheets_wargear"][did]; mel = [g for g in gear if g["type"] == "Melee"]; rng = [g for g in gear if g["type"] == "Ranged"]
        calls, dropped, weapon_matches = [], [], {}
        psy = [g for g in rng if "psychic" in g["description"].lower() and "character" in kws]   # a character's psychic attack is a power; a squad's or vehicle's psychic gun stays a gun
        if psy: calls.append("psychic attack " + ", ".join(sorted({g['name'] for g in psy})) + ": use a power from the army's psychic list"); rng = [g for g in rng if g not in psy]
        # weapons -> items
        ids = {}
        for base, rows in collections.OrderedDict((b, [g for g in rng if g["name"].split(" - ")[0].strip() == b]) for b in dict.fromkeys(g["name"].split(" - ")[0].strip() for g in rng)).items():
            pid = P.weapon.get(norm(base, True)) or P.item.get(norm(base, True))
            if pid: ids[base.lower()] = pid; weapon_matches[base] = pid; continue
            w = convert_weapon(rows, P); new_weapons.setdefault(w["id"], w); ids[base.lower()] = w["id"]; weapon_matches[base] = w["id"] + " (converted)"
        for g in mel:
            mid = melee_id(g, A.get("melee", [])); ids[g["name"].split(" - ")[0].strip().lower()] = mid; weapon_matches[g["name"]] = mid
        def find(n):
            n = re.sub(r"^\d+\s+", "", n.strip()).strip(" .")
            return ids.get(n.lower()) or ids.get(n.lower().rstrip("s")) or P.weapon.get(norm(n, True)) or P.item.get(norm(n, True))
        def item_of(n):
            i = find(n)
            if not i: calls.append(f"item '{re.sub(r'^[0-9]+ ', '', n.strip())}' has no period item: not encoded")
            return i
        # loadout: the clause for every model, or for the rank and file
        clauses = re.findall(r"<b>(.*?)</b>(.*?)(?=<b>|$)", r["loadout"] or "", re.S)
        main_cl = next((c for c in clauses if "every model" in c[0].lower()), None) or (clauses[-1] if clauses else ("", ""))
        equipment = [i for i in (item_of(x) for x in re.split(r";|, (?=\d)", text(main_cl[1])) if x.strip()) if i]
        if len(clauses) > 1:
            calls.append("loadout differs by model: " + " | ".join(re.sub(r"(?i)^(every |the )?(.*?) (?:is|are) equipped with:?$", r"\2", text(a)) + ": " + ", ".join(re.sub(r"^\d+\s+", "", x.strip(" .")) for x in text(b).split(";") if x.strip(" .")) for a, b in clauses))
        # size
        comp = [text(c["description"]) for c in tabs["Datasheets_unit_composition"][did]]
        mn = mx = 0
        for c in comp:
            m = re.match(r"(\d+)(?:-(\d+))?\s", c)
            if m: mn += int(m[1]); mx += int(m[2] or m[1])
        size = {"min": mn or 1, "max": mx or 1, "text": "; ".join(comp)}
        if role == "character" and size["min"] > 1:   # a squad is never an independent character in 4th: priced and built as veterans
            role = "trooper"; calls.append("a squad of characters: converted as troopers (period Command Squads and Honour Guard)")
        # points
        costs = sorted((int(re.match(r"(\d+)", c["description"])[1]), int(c["cost"])) for c in tabs["Datasheets_models_cost"][did] if c["cost"].strip() and re.match(r"\d+ model", c["description"]))
        per11 = costs[0][1] / costs[0][0] if costs else None
        # rules
        rules, unit_rules = [], []
        if "adeptus astartes" in kws and "vehicle" not in kws: rules.append("usr.and-they-shall-know-no-fear")
        if "vehicle" not in kws and o.get("army_rules", True): rules += A.get("army_rules", [])   # the period army's own bundle (Grey Knights: dh.grey-knights)
        for a in tabs["Datasheets_abilities"][did]:
            an = abil.get(a["ability_id"]) or a["name"]; par = a["parameter"]
            if a["type"] == "Core":
                if an == "Deep Strike": unit_rules.append({"id": "conv.deep-strike", "title": "Deep Strike", "summary": "May Deep Strike when the mission allows it.", "see_also": ["battle.mission-special-rules"]})
                elif an == "Feel No Pain":
                    if par.startswith("4"): rules.append("usr.feel-no-pain")
                    else: dropped.append(f"Feel No Pain {par} (4th edition Feel No Pain is a fixed 4+)")
                elif an in CORE_RULES: rules.append(CORE_RULES[an])
                elif an not in DROPPED_CORE: dropped.append(f"{an} {par}".strip())
            elif a["type"] == "Faction": dropped.append(f"{an} (army rule; the period army rules apply)")
            elif a["type"] in ("Datasheet", "Wargear"): dropped.append(an or text(a["description"])[:60])
        if "psyker" in kws: rules.append("characters.psychic-powers"); calls.append("psyker: one or two powers from the parent codex's psychic list")
        rules += o.get("rules", []); unit_rules += o.get("unit_rules", [])
        kept = {x.get("from") for x in o.get("unit_rules", []) if x.get("from")}
        dropped = [d for d in dropped if d not in kept and d.split(" (")[0] not in o.get("kept", "")]
        rules = list(dict.fromkeys(rules))
        # unit type and slot
        if "vehicle" in kws: ut = "vehicle"
        elif "mounted" in kws: ut = "bike"
        elif "jump pack" in kws or "fly" in kws: ut = "jump-infantry"
        elif "monster" in kws: ut = "monstrous-creature"
        elif "beast" in kws: ut = "beasts-cavalry"
        else: ut = "infantry"
        ut = o.get("unit_type", ut)
        rl = r["role"]
        slot = ("HQ" if "Character" in rl or "Epic Hero" in rl else "Troops" if rl == "Battleline" else "Transport" if rl == "Dedicated Transports"
                else "Fast Attack" if rl in ("Mounted", "Beast") or ut == "jump-infantry" or (rl == "Vehicle" and "fly" in kws)
                else "Elites" if rl in ("Infantry", "Walker") else "Heavy Support")
        slot = o.get("slot", slot)
        u = {"id": slug(name), "name": name, "slot": slot}
        if "epic hero" in kws: u.update({"limit": "0-1", "special_character": True})
        u["unit_type"] = ut
        bs11 = min((num(g["BS_WS"]) for g in rng if num(g["BS_WS"])), default=None)
        ws11 = min((num(g["BS_WS"]) for g in mel if num(g["BS_WS"])), default=None)
        a11 = max((num(g["A"]) for g in mel if num(g["A"])), default=1)
        bm = min(mel, key=lambda g: (num(g["AP"].replace("-", "")) or 0, num(g["S"]) or 0), default=None)
        BS = role_val(SL["BS"], f"{bs11 or ws11}+", role) if (bs11 or ws11) else 0   # melee-only datasheets print no BS: use the WS skill
        WS = role_val(SL["WS"], f"{ws11}+", role) if ws11 else 1
        pts_role = "vehicle" if ut == "vehicle" else role
        def price(per, front=None):
            if per is None: calls.append("no 11th edition points"); return None, None
            r_ = T["points"]["vehicle_by_front"].get(front, ratio.get(pts_role)) if front else ratio.get(pts_role, ratio["character"])
            dflt = per * r_
            if ut == "vehicle": return int(round(dflt / 5) * 5), [int(round(dflt * .85 / 5) * 5), int(round(dflt * 1.15 / 5) * 5)]
            lim = {**T["points"]["class_limits"], **(A.get("class_limits") or {})}.get("primarch" if "primarch" in kws else "epic hero" if "epic hero" in kws else role)
            if lim and size["max"] == 1 and not lim[0] <= dflt <= lim[1]:       # single characters only
                calls.append(f"default {round(dflt)} outside the class range {lim}: moved to its edge (points.yaml class_limits)")
                dflt = min(max(dflt, lim[0]), lim[1])
            return int(round(dflt)), [int(round(dflt * .85)), int(round(dflt * 1.15))]
        if ut == "vehicle":
            m = tabs["Datasheets_models"][did][0]; t11, w11 = num(m["T"]), num(m["W"])
            walker = "walker" in kws
            hulls = [h for h in T["vehicles"]["hulls"] if look({h["T"]: 1}, t11) and look({h["W"]: 1}, w11)] or T["vehicles"]["hulls"]
            fly = "fly" in kws
            h = next((h for h in hulls if ("walker" in h["type"]) == walker and ("skimmer" in h["type"]) == fly), None) \
                or next((h for h in hulls if ("walker" in h["type"]) == walker), hulls[0])
            f, s, rr = (int(x) for x in h["armour"].split("/"))
            pts, prange = price(per11, f)                                # per model, as period squadrons print it
            types = ["walker"] if walker else ["fast", "skimmer"] if fly else ["tank"]
            if not walker: equipment = [e for e in equipment if e != "close-combat-weapon"]
            v = {"points": pts, "points_range": prange, "front": f, "side": s, "rear": rr, "BS": BS or 4, "type": types}
            if walker:
                v.update({"WS": WS, "S": 10 if any((num(g["S"]) or 0) >= 10 for g in mel) else 6, "I": dfl["I"], "A": role_val(SL["A"], a11, "character" if role == "character" else "monster")})
            cap = re.search(r"transport capacity of (\d+)", text(r["transport"]))
            if cap: v["transport"] = int(cap[1])
            v.update(o.get("stats", {}))
            u["vehicle"] = v
            calls.append(f"hull: T{t11} W{w11} -> {h['armour']} ({h['examples']})")
        else:
            profs = []
            for m in tabs["Datasheets_models"][did]:
                inv = m["inv_sv"] if m["inv_sv"] not in ("", "-") else None
                sv = m["Sv"] if num(m["Sv"]) and num(m["Sv"]) <= 6 else "-"
                Ld = role_val(SL["Ld"], m["Ld"], "character" if role == "character" else "trooper") if role == "character" else dfl["Ld"]
                W = role_val(SL["W"], m["W"], role)
                if role == "trooper" and "gravis" in kws: W = 2       # owner decision primaris-toughness, 2026-12-28
                if role == "trooper" and "terminator" in kws: W = 1   # every period Terminator is W1
                if role == "trooper" and ut == "beasts-cavalry": W = 2   # statlines.yaml W note: 2 for beasts and cavalry
                if role == "trooper" and ut == "bike": W = 2 if (num(m["W"]) or 1) >= 6 else 1   # period bike W1 (Outrider W4), attack bike W2 (ATV W8)
                p = {"name": (m["name"].title() if m["name"].isupper() else m["name"]) or name, "points": None, "WS": WS, "BS": BS, "S": look(SL["S"], bm["S"]) if bm else 3,
                     "T": look(SL["T"], m["T"]), "W": W, "I": dfl["I"] + (1 if role == "character" else 0),
                     "A": role_val(SL["A"], a11, role), "Ld": Ld, "Sv": sv}
                if ut == "bike": p["T"] = f'{p["T"]} ({p["T"] + 1})'      # period lists print the bike's +1 T
                if inv: p["invulnerable"] = look(SL["Inv"], inv + "+") if inv.endswith("+") else look(SL["Inv"], inv + "++")
                for k, v in (A.get("stat_floor") or {}).items(): p[k] = max(p[k], v)   # the period army's baseline (Grey Knights WS 5)
                if "epic hero" in kws: p["WS"] = min(p["WS"] + 1, 7); p["Ld"] = 10
                if "primarch" in kws: p.update(SL["archetypes"]["primarch"])   # demigods: a whole archetype profile
                p["points"], p["points_range"] = price(per11)
                p.update(A.get("stats", {})); p.update(o.get("stats", {}))   # the army file's stat calls, per unit last
                if p.get("invulnerable") is None: p.pop("invulnerable", None)
                profs.append(p)
            u["profiles"] = profs
        u["size"] = size
        u["equipment"] = list(dict.fromkeys(equipment + o.get("add_equipment", [])))
        options, uncoded = [], []
        for x in tabs["Datasheets_options"][did]:
            if text(x["description"]).startswith("*") or text(x["description"]) == "None": continue   # a footnote; an empty line
            if any(k in x["description"] for k in o.get("options_done", [])): continue   # handled in the army file
            op = encode_option(x["description"], find, lambda i: item_price(i, P, new_weapons), f"option-{len(options) + 1}")
            if op: options.append(op)
            else: uncoded.append(option_short(x["description"]))
        options += o.get("options", [])
        if options: u["options"] = options
        if uncoded: u["options_11th"] = uncoded; calls.append("options not encoded: options_11th lists them (item names only)")
        if rules: u["rules"] = rules
        if unit_rules: u["unit_rules"] = unit_rules
        if o.get("notes"): u["notes"] = o["notes"]
        u.update(o.get("set", {}))                                     # unit fields set in the army file (uses_slot, faith)
        u["conversion"] = {"origin": "adapted", "modern_source": {"datasheet": name, "edition": 11, "source": src.get(r["source_id"]), "role": rl},
                           "method": "assembled", "class": role, "weapon_matches": weapon_matches,
                           "rules_kept": [x["title"] for x in unit_rules] + rules, "rules_dropped": dropped,
                           "points_11th": {"per_model": round(per11, 1) if per11 else None, "ratio": ratio.get(pts_role, ratio["character"])},
                           **({"kept": o["kept"]} if o.get("kept") else {}),
                           "calls": calls + o.get("calls", [])}
        units[slot].append(u)
    write(A, out_dir, units, new_weapons, skipped)


FILES = {"HQ": "units-hq", "Elites": "units-elites", "Troops": "units-troops", "Fast Attack": "units-fast-attack", "Heavy Support": "units-heavy-support", "Transport": "transports"}


class Dumper(yaml.SafeDumper): pass
Dumper.add_representer(type(None), lambda d, _: d.represent_scalar("tag:yaml.org,2002:null", "null"))
def _flat(v): return not isinstance(v, (dict, list)) or (isinstance(v, list) and all(not isinstance(x, (dict, list)) for x in v))
Dumper.add_representer(dict, lambda d, v: d.represent_mapping("tag:yaml.org,2002:map", v, flow_style=all(_flat(x) for x in v.values()) and len(v) <= 14))


def dump(obj): return yaml.dump(obj, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=140, default_flow_style=None)


def write(A, out_dir, units, new_weapons, skipped):
    os.makedirs(out_dir, exist_ok=True)
    head = f"# {A['name']}: drafted by tools/convert_modern.py from the Wahapedia 11th edition export and bok/conversion/.\n# Reviewed entries are the source now; judgement calls belong in bok/conversion/armies/.\n"
    fac = {"faction": {"id": A["list"], "name": A["name"], "kind": "converted", "family": A["family"], "source_label": "Converted from 11th edition",
                       "parent": A.get("parent"), **({"also_uses": A["also_uses"]} if A.get("also_uses") else {}), "source": {"book": "wahapedia-11e"}, "status": "draft"},
           "list_changes": {"uses_parent_units": "all"}, "army_rules": [],
           "not_converted": skipped}
    open(os.path.join(out_dir, "faction.yaml"), "w", encoding="utf-8").write(head + dump(fac))
    if not new_weapons and os.path.exists(os.path.join(out_dir, "weapons.yaml")): os.remove(os.path.join(out_dir, "weapons.yaml"))
    if new_weapons:
        open(os.path.join(out_dir, "weapons.yaml"), "w", encoding="utf-8").write(head + "# Weapons with no period namesake, built from bok/conversion/weapons.yaml. from_11th keeps the source profile.\n" + dump({"ranged": sorted(new_weapons.values(), key=lambda w: w["id"])}))
    for f in set(FILES.values()) - {FILES[k] for k in units}:            # a slot emptied since the last draft (the tool's own output)
        if os.path.exists(os.path.join(out_dir, f + ".yaml")): os.remove(os.path.join(out_dir, f + ".yaml"))
    for slot, us in units.items():
        open(os.path.join(out_dir, FILES[slot] + ".yaml"), "w", encoding="utf-8").write(head + dump({"units": us}))
    print(f"{A['list']}: {sum(len(v) for v in units.values())} units drafted ({', '.join(f'{k} {len(v)}' for k, v in units.items())}), {len(new_weapons)} new weapons, {len(skipped)} not converted")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], "--force" in sys.argv)
