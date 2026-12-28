#!/usr/bin/env python3
"""How strong a unit is next to a squad of 5 Intercessors, in 11th edition and in 4th (plan phase E).

  python3 tools/power_compare.py            reference pairs, then the primarchs fitted to their 11th ratios

Owner direction (2026-12-28): a converted unit keeps the relationship it has in 11th with a baseline
squad. Each metric is divided by the same metric for 5 Intercessors in the same edition:
  tough_small   shots of a basic gun to destroy the unit (11th bolt rifle, 4th boltgun)
  tough_at      shots of a lascannon to destroy it
  tough_melee   power weapon attacks to destroy it
  kill_meq      Intercessor wounds it deals in one turn (shooting at half range plus a charge)
  kill_teq      the same against Terminators
  points        its points
Plain expected values: no rerolls beyond twin-linked, no cover, no Feel No Pain in 4th.
Reads the Wahapedia export (cache/wahapedia-11e/) and the built lists (data/lists/, tools/build.sh first).
"""
import itertools, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modern_fit import ROOT, rd

# ---------- 11th edition ----------
def avg(v):
    v = str(v).strip().upper().replace(" ", "")
    if v in ("", "-", "N/A"): return 0
    m = re.fullmatch(r"(\d*)D(\d)(?:\+(\d+))?", v)
    if m: return (int(m[1] or 1)) * (int(m[2]) + 1) / 2 + int(m[3] or 0)
    m = re.match(r"\d+", v)
    return int(m[0]) if m else 0

def p_up(n): return max(0, min(6, 7 - n)) / 6          # chance to roll n+ on a D6

def wound11(S, T): return p_up(2 if S >= 2 * T else 3 if S > T else 4 if S == T else 6 if 2 * S <= T else 5)

def dmg11(w, tgt, melee=False):
    """expected damage of one weapon (all its attacks) against one target model profile"""
    d = w["desc"]; A = avg(w["A"])
    if not melee and "rapid fire" in d: A += avg(re.search(r"rapid fire (\S+)", d)[1])
    hit = 1 if "torrent" in d else p_up(int(w["skill"]) if w["skill"].isdigit() else 4)
    sus = re.search(r"sustained hits (\S+)", d)
    hits = A * hit + (A / 6 * avg(sus[1]) if sus and "torrent" not in d else 0)
    wnd = wound11(w["S"], tgt["T"]); wnd = wnd + (1 - wnd) * wnd if "twin-linked" in d else wnd
    if "lethal hits" in d and "torrent" not in d: hits, auto = hits - A / 6, A / 6
    else: auto = 0
    sv = min(tgt["Sv"] + w["AP"], tgt.get("inv") or 7)
    unsaved = (hits * wnd + auto) * (1 - p_up(sv))
    return unsaved * min(avg(w["D"]), tgt["W"]) * (1 - p_up(tgt.get("fnp") or 7))

def sheet11(name, faction=None):
    ds = next(r for r in rd("Datasheets") if r["name"].replace("\u2019", "'") == name and r["virtual"] != "true" and (not faction or r["faction_id"] == faction))
    did = ds["id"]
    mods = [m for m in rd("Datasheets_models") if m["datasheet_id"] == did]
    m = mods[0]
    fnp = next((int(a["parameter"][0]) for a in rd("Datasheets_abilities") if a["datasheet_id"] == did and a["name"] == "Feel No Pain" and a["parameter"][:1].isdigit()), None)
    comp = [c["description"] for c in rd("Datasheets_unit_composition") if c["datasheet_id"] == did]
    n = sum(int(re.match(r"(\d+)", re.sub(r"<[^>]+>", "", c))[1]) for c in comp if re.match(r"\d", re.sub(r"<[^>]+>", "", c))) or 1
    cost = next(int(c["cost"]) for c in rd("Datasheets_models_cost") if c["datasheet_id"] == did and c["cost"].strip() and re.match(r"\s*\d+ model", c["description"]))
    load = re.sub(r"<[^>]+>", " ", ds["loadout"] or "").lower()
    load = load.split("equipped with:")[-1]
    names = [re.sub(r"^\s*\d+\s+", "", x).strip(" .") for x in re.split(r";|, (?=\d)", load) if x.strip(" .")]
    ws = []
    for g in rd("Datasheets_wargear"):
        if g["datasheet_id"] != did: continue
        base = re.split(r" [-\u2013\ufffd] ", g["name"])[0].strip().lower()
        if any(base == x or base.rstrip("s") == x.rstrip("s") for x in names):
            ws.append({"type": g["type"], "A": g["A"], "skill": g["BS_WS"], "S": avg(g["S"]), "AP": avg(g["AP"].replace("-", "")), "D": g["D"], "desc": g["description"].lower()})
    T = avg(m["T"]); W = avg(m["W"]); Sv = avg(m["Sv"]); inv = avg(m["inv_sv"]) or None
    return {"name": name, "n": n, "T": T, "W": W, "Sv": Sv, "inv": inv, "fnp": fnp, "points": cost, "weapons": ws}

def metrics11(u, int_, term):
    tgt = {k: u[k] for k in ("T", "W", "Sv", "inv", "fnp")}
    total = u["n"] * u["W"]
    bolt = {"A": "1", "skill": "3", "S": 4, "AP": 1, "D": "1", "desc": ""}
    las = {"A": "1", "skill": "3", "S": 12, "AP": 3, "D": "D6+1", "desc": ""}
    sword = {"A": "1", "skill": "3", "S": 5, "AP": 2, "D": "1", "desc": ""}
    def kill(t):
        rng = [w for w in u["weapons"] if w["type"] == "Ranged"]
        pist = [w for w in rng if "pistol" in w["desc"]]; main = [w for w in rng if "pistol" not in w["desc"]] or pist[:1]
        shoot = sum(dmg11(w, t) for w in main)
        mel = max((dmg11(w, t, True) for w in u["weapons"] if w["type"] == "Melee"), default=0)
        return u["n"] * (shoot + mel)
    return {"tough_small": total / dmg11(bolt, tgt), "tough_at": total / dmg11(las, tgt), "tough_melee": total / dmg11(sword, tgt),
            "kill_meq": kill(int_), "kill_teq": kill(term), "points": u["points"]}

# ---------- 4th edition ----------
MELEE = {"power-weapon": (1, True), "force-weapon": (1, True), "nemesis-force-weapon": (1, True), "lightning-claw": (1, True),
         "power-fist": (2, True), "thunder-hammer": (2, True), "chainfist": (2, True), "daemonhammer": (2, True)}

def wound4(S, T):
    d = S - T
    return p_up(2 if d >= 2 else 3 if d == 1 else 4 if d == 0 else 5 if d == -1 else 6 if d >= -3 else 7)

def hit4(ws, wd): return p_up(3 if ws > wd else 5 if wd > 2 * ws else 4)

def unsaved4(AP, tgt, ignore=False):
    sv = 7 if ignore or (AP and AP <= tgt["Sv"]) else tgt["Sv"]
    return 1 - p_up(min(sv, tgt.get("inv") or 7))

def shots4(w):
    t = str(w.get("type", "")); n = re.search(r"(\d+)", t)
    k = 2 if t.startswith("Rapid") else int(n[1]) if n else 1
    tr = w.get("traits", []) or []
    return k * (3 if "weapons.large-blast" in tr else 2 if "weapons.blast" in tr or "weapons.template" in tr else 1)

def per_wound4(S, tgt): return tgt["W"] if S >= 2 * tgt["T"] else 1        # instant death removes the whole model

def metrics4(u, int4, term4):
    p = u["p"]; tgt = {"T": p["T"], "W": p["W"], "Sv": p["Sv"], "inv": p.get("inv"), "WS": p["WS"]}
    total = u["n"] * p["W"]
    def tough(S, AP, hit, ignore=False):
        d = hit * wound4(S, p["T"]) * unsaved4(AP, tgt, ignore) * per_wound4(S, tgt)
        return total / d if d else math.inf
    def kill(t):
        shoot = 0
        for w in u["ranged"]:
            m = (w.get("modes") or [w])[0]
            S = m["S"] if isinstance(m.get("S"), int) else p["S"]; AP = m["AP"] if isinstance(m.get("AP"), int) else 0
            hit = 1 if "weapons.template" in (m.get("traits") or []) else p_up(7 - min(p["BS"], 6))
            shoot += shots4(m) * hit * wound4(S, t["T"]) * unsaved4(AP, t) * per_wound4(S, t)
        mul, ign = max((MELEE.get(i, (1, False)) for i in u["melee"]), default=(1, False))
        S = min(10, p["S"] * mul); ign = ign or u.get("mc")
        mel = (p["A"] + 1) * hit4(p["WS"], t["WS"]) * wound4(S, t["T"]) * unsaved4(0, t, ign) * per_wound4(S, t)
        return u["n"] * (shoot + mel)
    return {"tough_small": tough(4, 5, p_up(3)), "tough_at": tough(9, 2, p_up(3)), "tough_melee": tough(4, 0, hit4(4, p["WS"]), True),
            "kill_meq": kill(int4), "kill_teq": kill(term4), "points": u["points"]}

LISTS = {}
def unit4(ref, prof=None, n=None):
    lid, uid = ref.split(":")
    if lid not in LISTS:
        js = open(os.path.join(ROOT, "data", "lists", lid + ".js"), encoding="utf-8").read()
        LISTS[lid] = json.loads(js[js.index("\n") + 1:js.rindex(")")])
    A = LISTS[lid]; u = next(x for x in A["units"] if x["id"] == uid)
    pr = next(x for x in u["profiles"] if not prof or x["name"] == prof)
    num = lambda v: int(re.match(r"\d+", str(v))[0]) if re.match(r"\d+", str(v)) else 0
    eq = u.get("equipment") or []
    inv = pr.get("invulnerable") or pr.get("Inv")
    if not inv and "terminator-armour" in eq or "terminator" in uid and not inv: inv = "5+"
    p = {k: num(pr.get(k)) for k in ("WS", "BS", "S", "T", "W", "A")}
    p["Sv"] = num(str(pr.get("Sv", "7")).split("/")[0]) or 7; p["inv"] = num(inv) if inv else None
    n = n or u["size"]["min"]
    return {"name": u["name"], "n": n, "p": p, "ranged": [A["weapons"][i] for i in eq if i in A["weapons"] and A["weapons"][i].get("group") != "close_combat"],
            "melee": [i for i in eq if i in MELEE], "mc": u.get("unit_type") == "monstrous-creature", "points": (pr.get("points") or 0) * n}

# ---------- report ----------
KEYS = ("tough_small", "tough_at", "tough_melee", "kill_meq", "kill_teq", "points")
def rel(m, base): return {k: m[k] / base[k] for k in KEYS}
def fmt(r): return "  ".join(f"{k} {r[k]:5.2f}" for k in KEYS)

def main():
    I11 = sheet11("Intercessor Squad", "SM"); T11 = sheet11("Terminator Squad", "SM")
    int11 = {"T": I11["T"], "W": I11["W"], "Sv": I11["Sv"], "inv": None}; term11 = {"T": T11["T"], "W": T11["W"], "Sv": T11["Sv"], "inv": T11["inv"]}
    B11 = metrics11(I11, int11, term11)
    I4 = unit4("space-marines-11c:intercessor-squad"); T4u = unit4("space-marines-11c:terminator-squad")
    int4 = {"T": 4, "W": 1, "Sv": 3, "inv": None, "WS": 4}; term4 = {"T": 4, "W": 1, "Sv": 2, "inv": 5, "WS": 4}
    B4 = metrics4(I4, int4, term4)
    print("Each number is the unit's metric divided by 5 Intercessors' in the same edition.\n")
    refs = [("Terminator Squad", "SM", "space-marines-11c:terminator-squad", None), ("Captain", "SM", "space-marines-11c:commander", "Captain"),
            ("Bloodthirster", "CD", "chaos-daemons-4e:bloodthirster", None), ("Avatar of Khaine", "AE", "eldar-4e:avatar", None),
            ("C'tan Shard of the Nightbringer", "NEC", "necrons:nightbringer", None)]
    gods = {k: [] for k in KEYS}
    for n11, fac, ref, prof in refs:
        r11 = rel(metrics11(sheet11(n11, fac), int11, term11), B11); r4 = rel(metrics4(unit4(ref, prof), int4, term4), B4)
        print(f"{n11}\n  11th  {fmt(r11)}\n  4th   {fmt(r4)}")
        if n11 not in ("Terminator Squad", "Captain"):
            for k in KEYS:
                if math.isfinite(r4[k]): gods[k].append(r4[k] / r11[k])
    cal = {k: sorted(v)[len(v) // 2] for k, v in gods.items()}
    print("\nHow the period demigods translate (median 4th ratio / 11th ratio): " + fmt(cal))
    print("Primarchs: 4th profile fitted to their 11th ratios times that translation; points the same way.")
    for name, fac, ref in (("Roboute Guilliman", "SM", "space-marines-11c:roboute-guilliman"), ("Lion El'jonson", "SM", "dark-angels-11c:lion-eljonson")):
        r11 = rel(metrics11(sheet11(name, fac), int11, term11), B11)
        base = unit4(ref); best = None
        arch = {"WS": 9, "S": 6, "T": 6, "W": 5, "A": 5}           # statlines.yaml archetypes.primarch: ties go to it
        for WS, S, T, W, A, inv in itertools.product(range(6, 11), range(5, 9), range(5, 8), range(3, 9), range(3, 9), (3, 4)):   # T 7 at most: a boltgun can still wound
            base["p"].update(WS=WS, S=S, T=T, W=W, A=A, inv=inv, BS=6, Sv=2)
            r4 = rel(metrics4(base, int4, term4), B4)
            err = sum(math.log(r4[k] / (r11[k] * cal[k])) ** 2 if math.isfinite(r4[k]) else 10 for k in KEYS if k != "points")
            err += 0.01 * sum(abs(base["p"][k] - v) for k, v in arch.items())
            if not best or err < best[0]: best = (err, dict(base["p"]), r4)
        err, p, r4 = best
        pts = round(r11["points"] * cal["points"] * B4["points"] / 5) * 5
        r4["points"] = pts / B4["points"]
        r11 = {k: r11[k] * cal[k] for k in KEYS}
        print(f"{name}  WS {p['WS']} S {p['S']} T {p['T']} W {p['W']} A {p['A']} {p['Sv']}+/{p['inv']}++  {pts} points (fit error {err:.2f})\n  target{fmt(r11)}\n  4th   {fmt(r4)}")


if __name__ == "__main__":
    main()
