#!/usr/bin/env python3
"""Which current 11th edition datasheets a converted list cannot field yet (plan phase E).

  python3 tools/coverage_modern.py [list-id ...]      (default: every list with an army file)

The aim is every current model playable in 4th edition: a datasheet is covered when the built list
(data/lists/<id>.js, so run tools/build.sh first) has a unit converted from it, the period unit its
army file names under period_matches, or a unit of the same name. Out-of-scope roles are listed apart.
"""
import glob, json, os, re, sys
import yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modern_fit import ROOT, rd, norm


def main(ids):
    src = {r["id"]: r["name"] for r in rd("Source")}
    armies = {A["list"]: A for A in (yaml.safe_load(open(f, encoding="utf-8")) for f in glob.glob(os.path.join(ROOT, "bok", "conversion", "armies", "*.yaml")))}
    total = 0
    for lid in ids or sorted(armies):
        A = armies[lid]
        js = open(os.path.join(ROOT, "data", "lists", lid + ".js"), encoding="utf-8").read()
        units = json.loads(js[js.index("\n") + 1:js.rindex(")")])["units"]
        have_ids = {u["id"] for u in units}
        have_names = {norm(u["name"]) for u in units}
        have_from = {(u.get("conversion") or {}).get("modern_source", {}).get("datasheet") for u in units}
        missing, scope = [], []
        for r in rd("Datasheets"):
            if r["faction_id"] != A["faction"] or src.get(r["source_id"]) not in A["sources"] or r["virtual"] == "true": continue
            n = r["name"]
            if n in have_from or norm(n) in have_names or re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-") in have_ids or (A.get("period_matches") or {}).get(n) in have_ids: continue
            (scope if r["role"] in A["skip_roles"] or n in (A.get("skip_units") or {}) else missing).append(n)
        missing, scope = sorted(set(missing)), sorted(set(scope))
        total += len(missing)
        print(f"{lid}: {len(missing)} not fielded" + (": " + ", ".join(missing) if missing else "") + (f"; out of scope: {', '.join(scope)}" if scope else ""))
    return total


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
