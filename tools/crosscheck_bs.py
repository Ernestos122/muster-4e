"""Compare the period lists with the community BattleScribe 3rd edition data, as a second look (plan step A7).

usage: python3 tools/crosscheck_bs.py <clone of github.com/ksnyder1986/Warhammer-40k-3rd-Edition>

Reads bok/crosscheck/battlescribe-3e.yaml (which catalogue goes with which list, and how each difference was
settled) and data/lists/*.js. For every BOK profile whose unit is found in the catalogue by name, compares the
characteristics and the per-model cost. Notation-only differences (4(5) and 4, 2+1 and 3, 3+/5+ and 3+) are
ignored. Prints a line per list and every difference that has no resolution yet; exits 1 if there is one.
The books stay the source: a difference is settled by re-reading the page image, never by taking the outside value.
"""
import json, os, re, sys, xml.etree.ElementTree as ET
import yaml

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATS = ['WS', 'BS', 'S', 'T', 'W', 'I', 'A', 'Ld', 'Sv']
VEH = {'Front Armor': 'front', 'Side Armor': 'side', 'Rear Armor': 'rear', 'BS': 'BS'}
GST = 'Warhammer 40k 3rd Edition.gst'
norm = lambda s: re.sub(r'[^a-z0-9]', '', str(s).lower().replace('&', 'and'))
tag = lambda e: e.tag.split('}')[-1]


def canon(v):
    """Comparable form of a characteristic: '4(5)' -> '4', '2+1' -> '3', '3+/5+' -> '3', 'D3(+3)' -> 'D3+3'."""
    s = str(v).replace(' ', '')
    if s in ('', '-', '*'): return None
    if re.fullmatch(r'\d+\(?\+\d+\)?', s): return str(sum(map(int, re.findall(r'\d+', s))))   # 2+1, 3(+1)
    s = re.sub(r'^(\d+)\(.*\)$', r'\1', s).replace('(', '').replace(')', '')
    return s.split('/')[0].rstrip('+')


class Catalogue:
    def __init__(self, clone, cat):
        self.prof, self.ent, self.own, self.linked = {}, {}, {}, {}
        todo, done = [GST, cat], set()
        while todo:                                       # the catalogue, the game system and linked catalogues
            f = todo.pop(0)
            if f in done or not os.path.exists(os.path.join(clone, f)): continue
            done.add(f)
            for e in ET.parse(os.path.join(clone, f)).getroot().iter():
                t = tag(e)
                if t == 'catalogueLink': todo.append(e.get('name') + '.cat')
                if t == 'profile' and e.get('typeName') in ('Unit', 'Vehicle', 'Walker', 'Transport'):
                    ch = {c.get('name'): (c.text or '').strip() for c in e.iter() if tag(c) == 'characteristic'}
                    self.prof.setdefault(e.get('id'), (e.get('name'), ch))
                if t in ('selectionEntry', 'selectionEntryGroup'):
                    self.ent.setdefault(e.get('id'), e)
                    (self.own if f == cat else self.linked).setdefault(norm(e.get('name')), []).append(e)

    def find(self, names):
        for d in (self.own, self.linked):
            for n in names:
                if norm(n) in d: return d[norm(n)]
        for d in (self.own, self.linked):                 # 'Wolf Lord Ragnar Blackmane' for 'Ragnar Blackmane'
            for n in names:
                k = sorted((k for k in d if norm(n) and norm(n) in k), key=len)
                if k: return d[k[0]]
        return None

    @staticmethod
    def cost(e):
        for c in e:
            if tag(c) == 'costs':
                for k in c:
                    if k.get('name') == 'pts': return float(k.get('value') or 0)
        return None

    def models(self, e, depth=0, seen=None):
        """[(entry name, cost, [(profile name, characteristics)])] for e and everything under it."""
        seen = set() if seen is None else seen
        if depth > 6 or id(e) in seen: return []
        seen.add(id(e))
        profs = []
        for c in e:
            if tag(c) == 'profiles': profs += [self.prof[p.get('id')] for p in c if p.get('id') in self.prof]
            if tag(c) == 'infoLinks':
                profs += [self.prof[l.get('targetId')] for l in c if l.get('type') == 'profile' and l.get('targetId') in self.prof]
        out = [(e.get('name'), self.cost(e), profs)]
        for c in e:
            if tag(c) in ('selectionEntries', 'selectionEntryGroups'):
                for s in c: out += self.models(s, depth + 1, seen)
            if tag(c) == 'entryLinks':
                for l in c:
                    t = self.ent.get(l.get('targetId'))
                    if t is None: continue
                    sub = self.models(t, depth + 1, seen)
                    if sub and self.cost(l): sub[0] = (l.get('name') or sub[0][0], self.cost(l), sub[0][2])
                    out += sub
        return out


def compare(lid, clone, cat):
    t = open(os.path.join(HERE, 'data', 'lists', lid + '.js'), encoding='utf-8').read()
    units = json.loads(t[t.index(',') + 1: t.rindex(')')])['units']
    c = Catalogue(clone, cat)
    res = {'units': 0, 'found': 0, 'profiles': 0, 'unmatched': 0, 'diffs': []}
    for u in units:
        if u.get('from_parent'): continue                 # compared in the parent list
        res['units'] += 1
        ents = c.find([x for x in (u.get('printed_name'), u['name']) if x])
        if not ents: continue
        res['found'] += 1
        ms = [m for e in ents for m in c.models(e)]
        veh = bool(u.get('vehicle'))
        profs = [dict(u['vehicle'], name=u['name'])] if veh else (u.get('profiles') or [])
        for p in profs:
            pn = norm(p.get('name'))
            hit = next((m for m in ms if norm(m[0]) == pn and m[2]), None) \
                or next((m for m in ms for q in m[2] if norm(q[0]) == pn), None) \
                or (ms[0] if len(profs) == 1 and ms[0][2] else None)
            if not hit: res['unmatched'] += 1; continue
            res['profiles'] += 1
            q = next((q for q in hit[2] if norm(q[0]) == pn), hit[2][0])
            d = []
            for ok, bk in (VEH.items() if veh else [(k, k) for k in STATS]):
                a, b = canon(p.get(bk, '')), canon(q[1].get(ok, ''))
                if a and b and a != b: d.append(f"{bk} {p.get(bk)}/{q[1].get(ok)}")
            try: pts = float(str(p.get('points')).lstrip('+'))
            except ValueError: pts = None
            if pts and hit[1] and pts != hit[1]: d.append(f"pts {pts:g}/{hit[1]:g}")
            if d: res['diffs'].append((u['id'], p.get('name'), d))
    return res


def main(clone):
    cfg = yaml.safe_load(open(os.path.join(HERE, 'bok', 'crosscheck', 'battlescribe-3e.yaml'), encoding='utf-8'))
    open_n = 0
    for lid, cat in cfg['lists'].items():
        r = compare(lid, clone, cat)
        done = cfg.get('resolved', {}).get(lid, {})
        todo = [x for x in r['diffs'] if x[0] not in done]
        open_n += len(todo)
        print(f"{lid}: {r['units']} units, {r['found']} found, {r['profiles']} profiles compared, "
              f"{len(r['diffs'])} differ ({len(r['diffs']) - len(todo)} settled), {r['unmatched']} not matched")
        for uid, pn, d in todo: print(f"  OPEN {uid} [{pn}]: {', '.join(d)}  (book/outside)")
    print('open differences:', open_n)
    return 1 if open_n else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
