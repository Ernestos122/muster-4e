#!/usr/bin/env python3
"""Fit the conversion tables (plan steps D2-D4, D6) on units that exist in both editions.

  python3 tools/modern_fit.py fetch   download the Wahapedia 11th edition data export to cache/wahapedia-11e/
  python3 tools/modern_fit.py match   pair every 11th edition datasheet with period units of the same name
                                      (writes cache/wahapedia-11e/matches.tsv and prints counts per faction)
  python3 tools/modern_fit.py fit     crosstabs of 11th edition stats, weapons and points against the period
                                      profiles of exact matches; the comments in bok/conversion/*.yaml quote them

The export is not stored in the repository (cache/ is ignored). Run build_data.py first: units are read
from data/lists/*.js.
"""
import collections, csv, glob, json, os, re, statistics, sys, urllib.request
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "cache", "wahapedia-11e")
URL = "https://wahapedia.ru/wh40k11ed/{}.csv"
TABLES = ["Last_update", "Factions", "Source", "Datasheets", "Datasheets_abilities", "Datasheets_keywords",
          "Datasheets_models", "Datasheets_options", "Datasheets_wargear", "Datasheets_unit_composition",
          "Datasheets_models_cost", "Datasheets_stratagems", "Datasheets_enhancements",
          "Datasheets_detachment_abilities", "Datasheets_leader", "Stratagems", "Abilities", "Enhancements",
          "Detachment_abilities", "Detachments"]
# 11th edition faction -> period list families searched for the same unit
FAM = {"SM": ["space-marines"], "GK": ["inquisition"], "AS": ["inquisition"], "AoI": ["inquisition", "imperial-guard"],
       "AM": ["imperial-guard"], "CSM": ["chaos-space-marines"], "DG": ["chaos-space-marines"], "TS": ["chaos-space-marines"],
       "WE": ["chaos-space-marines"], "EC": ["chaos-space-marines"], "CD": ["chaos-daemons", "chaos-space-marines"],
       "AE": ["eldar"], "DRU": ["dark-eldar"], "NEC": ["necrons"], "ORK": ["orks"], "TAU": ["tau"], "TYR": ["tyranids"],
       "GC": ["tyranids"], "AdM": ["imperial-guard"]}
STOP = ("squad", "unit", "the", "of", "squadron", "band", "mob", "brood", "team")


def rd(name):
    return list(csv.DictReader(open(os.path.join(CACHE, name + ".csv"), encoding="utf-8-sig"), delimiter="|"))


def norm(s, weapon=False):
    s = s.lower().replace("\u2019", "'").replace("'", "")
    s = re.sub(r"\(.*?\)", " ", s)
    if weapon: s = re.sub(r"\bmk\b.*|^twin |^twin-linked |^combi-? ?", " ", s.replace(" - ", " "))
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return " ".join(x[:-1] if x.endswith("s") and len(x) > 3 else x for x in s.split() if weapon or x not in STOP)


def num(v):
    m = re.match(r"(\d+)", str(v)); return int(m[1]) if m else None


def converted(lid):
    """lists drafted from modern data are never period anchors"""
    f = os.path.join(ROOT, "bok", "factions", lid, "faction.yaml")
    return os.path.exists(f) and ((yaml.safe_load(open(f, encoding="utf-8")) or {}).get("faction") or {}).get("kind") == "converted"


def period_units():
    fam = {lid: v["family"] for lid, v in yaml.safe_load(open(os.path.join(ROOT, "bok", "lists.yaml"), encoding="utf-8"))["lists"].items() if not converted(lid)}
    units = {}
    for f in glob.glob(os.path.join(ROOT, "data", "lists", "*.js")):
        lid = os.path.basename(f)[:-3]
        if lid not in fam: continue
        t = open(f, encoding="utf-8").read()
        for u in json.loads(t[t.index(",") + 1: t.rindex(")")])["units"]: units[(lid, u["name"])] = u
    return fam, units


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    for t in TABLES:
        req = urllib.request.Request(URL.format(t), headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(os.path.join(CACHE, t + ".csv"), "wb").write(data)
        print(f"{t:34} {len(data):>9} bytes")


def match():
    src = {r["id"]: r["name"] for r in rd("Source")}
    fam, units = period_units()
    period = collections.defaultdict(dict)
    for (lid, name) in units: period[fam.get(lid, "?")].setdefault(norm(name), []).append(lid)
    rows, tally = [], collections.Counter()
    for r in rd("Datasheets"):
        if r["virtual"] == "true": continue
        s = src.get(r["source_id"], ""); grp = "legends" if "Legends" in s or "Forge World" in s else "current"
        n, hit, how = norm(r["name"]), None, "none"
        for f in FAM.get(r["faction_id"], []):
            if n in period[f]: hit, how = period[f][n], "exact"; break
        if not hit:
            nw = set(n.split())
            for f in FAM.get(r["faction_id"], []):
                for pn, l in period[f].items():
                    pw = set(pn.split())
                    if pw and (pw <= nw or nw <= pw) and (len(pw) > 1 or len(nw) == 1):
                        hit, how = l + ["~" + pn], "maybe"; break
                if hit: break
        tally[(r["faction_id"], grp, how)] += 1
        rows.append((r["faction_id"], grp, how, r["name"], s, ",".join(hit or [])))
    with open(os.path.join(CACHE, "matches.tsv"), "w", encoding="utf-8") as o:
        for row in sorted(rows): o.write("\t".join(row) + "\n")
    print(f"{'fac':5}{'current: exact maybe none':>28}{'legends/FW: exact maybe none':>31}")
    tot = collections.Counter()
    for f in sorted({k[0] for k in tally}):
        row = [tally[(f, g, h)] for g in ("current", "legends") for h in ("exact", "maybe", "none")]
        for i, v in enumerate(row): tot[i] += v
        print(f"{f:5}" + "".join(f"{v:>{w}}" for v, w in zip(row, (12, 7, 7, 16, 7, 7))))
    print(f"{'all':5}" + "".join(f"{tot[i]:>{w}}" for i, w in zip(range(6), (12, 7, 7, 16, 7, 7))))


def pick(lids):
    for pref in (lambda l: l.endswith("-4e"), lambda l: l in ("space-marines", "space-wolves", "blood-angels", "dark-angels",
                 "chaos-space-marines", "imperial-guard", "tau-empire", "dark-eldar", "necrons", "witch-hunters", "daemonhunters"),
                 lambda l: True):
        for l in lids:
            if pref(l): return l


def show(X):
    for k, c in X.items():
        if sum(c.values()): print(f"== {k}\n   " + "; ".join(f"{a} x{n}" for a, n in sorted(c.items())))


def fit():
    ds = rd("Datasheets"); byname = collections.defaultdict(list)
    for r in ds: byname[(r["faction_id"], r["name"])].append(r["id"])
    models, gear, kw, cost = (collections.defaultdict(list) for _ in range(4))
    for r in rd("Datasheets_models"): models[r["datasheet_id"]].append(r)
    for r in rd("Datasheets_wargear"): gear[r["datasheet_id"]].append(r)
    for r in rd("Datasheets_keywords"): kw[r["datasheet_id"]].append(r["keyword"].lower())
    for r in rd("Datasheets_models_cost"):
        m = re.match(r"(\d+) model", r["description"])
        if m and r["cost"].strip(): cost[r["datasheet_id"]].append((int(m[1]), int(r["cost"])))
    fam, units = period_units()
    X = collections.defaultdict(collections.Counter); R = []
    for line in open(os.path.join(CACHE, "matches.tsv"), encoding="utf-8"):
        fac, grp, how, name, s, hit = line.rstrip("\n").split("\t")
        if how != "exact" or not byname[(fac, name)]: continue
        lid = pick(hit.split(",")); did = byname[(fac, name)][0]
        pu = next((u for (l, n), u in units.items() if l == lid and norm(n) == norm(name)), None)
        if not pu: continue
        profs = pu.get("profiles") or []
        mel = [g for g in gear[did] if g["type"] == "Melee"]; rng = [g for g in gear[did] if g["type"] == "Ranged"]
        for m in models[did]:
            p = next((p for p in profs if norm(p.get("name", "")) == norm(m["name"])), profs[0] if len(profs) == 1 else None)
            if not p and pu.get("vehicle"): p = pu["vehicle"]
            if not p: continue
            c = min(cost[did]) if cost[did] else None
            if "front" in p:
                X["vehicle T/W -> front/side/rear"][f"T{m['T']} W{m['W']} -> {p['front']}/{p.get('side')}/{p.get('rear')}"] += 1
                if c and isinstance(p.get("points"), int): R.append((c[1] / c[0], p["points"], fac, "vehicle"))
                continue
            k = kw[did]; role = "character" if "character" in k else "monster" if "monster" in k else "trooper"
            ws = min((num(g["BS_WS"]) for g in mel if num(g["BS_WS"])), default=None)
            bs = min((num(g["BS_WS"]) for g in rng if num(g["BS_WS"])), default=None)
            a = max((num(g["A"]) for g in mel if num(g["A"])), default=None)
            bm = min(mel, key=lambda g: (num(g["AP"].replace("-", "")) or 0, num(g["S"]) or 0), default=None)
            for stat, v11 in (("WS", f"{ws}+" if ws else None), ("BS", f"{bs}+" if bs else None), ("S", bm and bm["S"]),
                              ("T", m["T"]), ("W", m["W"]), ("A", a), ("Ld", m["Ld"])):
                if v11: X[f"{stat} {role}"][f"{v11} -> {p.get(stat)}"] += 1
            inv = m["inv_sv"] if m["inv_sv"] not in ("", "-") else None
            X["Sv"][f"{m['Sv']}{'/' + inv + '++' if inv else ''} -> {p.get('Sv')}"] += 1
            if c and isinstance(p.get("points"), int) and (len(models[did]) == 1 or m is models[did][-1]):
                R.append((c[1] / c[0], p["points"], fac, role))
    show(X)
    print("== points: 4th edition per model / 11th edition per model")
    by = collections.defaultdict(list)
    for m11, p4, fac, role in R: by[role].append(p4 / m11); by[f"{fac} {role}"].append(p4 / m11)
    for k, v in sorted(by.items()):
        if len(v) >= 5:
            v = sorted(v); print(f"   {k:16} n={len(v):3} median {statistics.median(v):.2f}  quartiles {v[len(v)//4]:.2f}-{v[3*len(v)//4]:.2f}")
    # weapons: same name in a period weapons table
    per = {}
    for f in glob.glob(os.path.join(ROOT, "bok", "factions", "*", "weapons.yaml")):
        if converted(os.path.basename(os.path.dirname(f))): continue
        d = yaml.safe_load(open(f, encoding="utf-8")) or {}
        for sec in ("ranged", "ordnance"):
            for w in d.get(sec) or []:
                if isinstance(w, dict) and "name" in w:
                    for md in w.get("modes") or [w]:
                        per.setdefault(norm(w["name"] + (" " + md["name"] if md is not w else ""), True), md)
    W, seen = collections.defaultdict(collections.Counter), set()
    for g in rd("Datasheets_wargear"):
        n = norm(g["name"], True); p = per.get(n)
        if g["type"] != "Ranged" or not p or (n, g["S"], g["AP"]) in seen: continue
        seen.add((n, g["S"], g["AP"]))
        W["weapon S"][f"{g['S']} -> {p.get('S')}"] += 1
        W["weapon AP"][f"{g['AP']} -> {p.get('AP')}"] += 1
        W["weapon range"][f"{g['range']} -> {p.get('range')}"] += 1
    show(W); print(f"pairs: weapons {len(seen)}, points {len(R)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    {"fetch": fetch, "match": match, "fit": fit}[sys.argv[1] if len(sys.argv) > 1 else "fit"]()
