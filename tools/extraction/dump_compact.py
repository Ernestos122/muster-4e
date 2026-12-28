# Prints one compact line per unit of a list (points, profiles, size) for cross-checking against outside sources.
import yaml,glob,os,sys
B='/home/claude/bok/bok/factions/'
K=['WS','BS','S','T','W','I','A','Ld','Sv']
for fac in sys.argv[1:]:
    print('##',fac)
    for f in sorted(glob.glob(B+fac+'/units-*.yaml'))+[B+fac+'/transports.yaml']:
        if not os.path.exists(f): continue
        for u in yaml.safe_load(open(f)).get('units',[]):
            if u.get('inherits') and not u.get('changes'): continue
            out=[]
            for p in u.get('profiles') or []:
                out.append(f"{p.get('name')} {p.get('points')}pt "+'/'.join(str(p.get(k,'')) for k in K))
            v=u.get('vehicle')
            if v: out.append(f"VEH {v.get('points')}pt F{v.get('front')} S{v.get('side')} R{v.get('rear')} BS{v.get('BS')}"+(f" WS{v.get('WS')} S{v.get('S')} I{v.get('I')} A{v.get('A')}" if 'WS' in v else ''))
            sz=u.get('size') or {}
            print(f"{u['name']} [{sz.get('min','')}-{sz.get('max','')}]"+(f" sq{u['squad_points']}" if u.get('squad_points') else '')+': '+' | '.join(out))
