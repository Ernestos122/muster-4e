import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import yaml, glob, os, sys
B=ROOT+'bok/'
core=set()
for f in glob.glob(B+'rules/*.yaml'):
    core|={r['id'] for r in yaml.safe_load(open(f))['rules']}
PROF=['WS','BS','S','T','W','I','A','Ld','Sv']
ok=True
for fd in sorted(glob.glob(B+'factions/*/')):
    name=os.path.basename(fd[:-1]); L=lambda n: yaml.safe_load(open(fd+n)) if os.path.exists(fd+n) else {}
    fac=L('faction.yaml'); arm=L('armoury.yaml'); wg=L('wargear.yaml'); wp=L('weapons.yaml'); ps=L('psychic.yaml')
    rules={r['id'] for r in fac.get('army_rules',[])}
    def ids_in(x):
        out=set()
        if isinstance(x,dict):
            if isinstance(x.get('id'),str): out.add(x['id'])
            for v in x.values(): out|=ids_in(v)
        elif isinstance(x,list):
            for v in x: out|=ids_in(v)
        return out
    items=ids_in(arm)|ids_in(wg)|ids_in(wp)|set(wp.get('twin_linked_variants',[]) if isinstance(wp,dict) else [])
    for extra in ('traits.yaml',):
        rules|=ids_in(L(extra))
    parent=(fac.get('faction') or {}).get('parent'); punits=set()
    if parent and os.path.isdir(B+'factions/'+parent):
        pd=B+'factions/'+parent+'/'; PL=lambda n: yaml.safe_load(open(pd+n)) if os.path.exists(pd+n) else {}
        items|=ids_in(PL('armoury.yaml'))|ids_in(PL('wargear.yaml'))|ids_in(PL('weapons.yaml'))|set((PL('weapons.yaml') or {}).get('twin_linked_variants',[]))
        rules|={r['id'] for r in (PL('faction.yaml') or {}).get('army_rules',[])}|ids_in(PL('traits.yaml'))
        for pf in sorted(glob.glob(pd+'units-*.yaml'))+[pd+'transports.yaml']:
            if os.path.exists(pf):
                for pu in (yaml.safe_load(open(pf)) or {}).get('units',[]):
                    punits.add(pu['id']); rules|={r['id'] for r in pu.get('unit_rules',[])}
    # grandparents and beyond: their items and rules are also in scope (a supplement of a supplement)
    # also_uses lists (a converted chapter list borrowing the converted Space Marine units) and their chains too
    uses=[x if isinstance(x,str) else next(iter(x)) for x in (fac.get('faction') or {}).get('also_uses') or []]   # 'list' or {list: [unit ids]}
    todo=([((PL('faction.yaml') or {}).get('faction') or {}).get('parent')] if parent else [])+uses; seen={parent}
    while todo:
        anc=todo.pop(0)
        if not anc or anc in seen or not os.path.isdir(B+'factions/'+anc): continue
        seen.add(anc); ad=B+'factions/'+anc+'/'; AL=lambda n: yaml.safe_load(open(ad+n)) if os.path.exists(ad+n) else {}
        items|=ids_in(AL('armoury.yaml'))|ids_in(AL('wargear.yaml'))|ids_in(AL('weapons.yaml'))|set((AL('weapons.yaml') or {}).get('twin_linked_variants',[]))
        rules|={r['id'] for r in (AL('faction.yaml') or {}).get('army_rules',[])}|ids_in(AL('traits.yaml'))
        for af in sorted(glob.glob(ad+'units-*.yaml'))+[ad+'transports.yaml']:
            if os.path.exists(af):
                for au in (yaml.safe_load(open(af)) or {}).get('units',[]): rules|={r['id'] for r in au.get('unit_rules',[])}
        todo.append(((AL('faction.yaml') or {}).get('faction') or {}).get('parent'))
    units=[]
    for f in sorted(glob.glob(fd+'units-*.yaml'))+[fd+'transports.yaml']:
        if os.path.exists(f): units+=(yaml.safe_load(open(f)) or {}).get('units',[])
    for u in units: rules|={r['id'] for r in u.get('unit_rules',[])}
    ids=[u['id'] for u in units]; errs=[]
    if len(ids)!=len(set(ids)): errs.append('duplicate unit ids')
    missing_items=set(); missing_rules=set()
    def chk_items(seq):
        for i in seq or []:
            if i not in items: missing_items.add(i)
    for u in units:
        if u.get('inherits'):
            if u['inherits'] not in punits: errs.append(f"{u['id']}: inherits unknown parent unit {u['inherits']}")
        elif u['unit_type']=='vehicle':
            v=u.get('vehicle') or errs.append(u['id']+': vehicle block missing') or {}
            for k in ('points','front','side','rear','BS'):
                if k not in v: errs.append(f"{u['id']}: vehicle.{k} missing")
        else:
            for p in u.get('profiles',[]):
                for k in PROF+['points']:
                    if k not in p: errs.append(f"{u['id']}/{p['name']}: {k} missing")
            if not u.get('profiles'): errs.append(u['id']+': no profiles')
        chk_items(u.get('equipment'))
        for e in u.get('equipment_exceptions',[]): chk_items(e['equipment'])
        for r in u.get('rules',[]):
            if r not in core and r not in rules: missing_rules.add(r)
        for t in u.get('transport',[]):
            if t['unit'] not in ids and t['unit'] not in punits: errs.append(f"{u['id']}: unknown transport {t['unit']}")
        oids=[o['id'] for o in u.get('options',[])]
        if len(oids)!=len(set(oids)): errs.append(u['id']+': duplicate option ids')
        for o in u.get('options',[]):
            chk_items(o.get('gives_up')); chk_items(o.get('takes')); chk_items(o.get('allowed'))
            for c in o.get('choices',[]):
                if 'item' in c: chk_items([c['item']])
                chk_items(c.get('items')); chk_items(c.get('gives_up'))
                if 'rule' in c and c['rule'] not in core and c['rule'] not in rules: missing_rules.add(c['rule'])
                if 'unit' in c and c['unit'] not in ids and c['unit'] not in punits: errs.append(f"{u['id']}: unknown unit {c['unit']}")
            for k in ('requires','excludes'):
                ref=(o.get(k) or {}).get('option')
                for r in ([ref] if isinstance(ref,str) else ref or []):
                    if r not in oids: errs.append(f"{u['id']}/{o['id']}: {k} unknown option {r}")
    print(f"{name}: {len(units)} units, {sum(len(u.get('profiles',[])) or 1 for u in units)} profiles, {len(items)} items, {len(rules)} faction rules, {len(ps.get('powers',[]))} powers")
    if missing_items: print('  items used but not defined:',sorted(missing_items)); ok=False
    if missing_rules: print('  rules not found:',sorted(missing_rules)); ok=False
    for e in errs: print('  ERROR',e); ok=False
print('OK' if ok else 'ISSUES FOUND')
