import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import yaml, glob, os
B=ROOT+'bok/'
ch=yaml.safe_load(open(B+'conversion/chassis.yaml'))
K=['WS','BS','S','T','W','I','A','Ld','Sv']
for fac,groups in ch.items():
    units={}
    for f in glob.glob(B+f'factions/{fac}/units-*.yaml')+[B+f'factions/{fac}/transports.yaml']:
        for u in yaml.safe_load(open(f))['units']: units[u['id']]=u
    res={}
    for g,rows in groups.items():
        print(f'\n[{fac} / {g}]')
        for c in rows:
            u=units[c['ref'][0]]
            if g=='vehicles':
                v=u['vehicle']; res[c['id']]=v
                print(f"  {c['id']:16s} {v['points']:>4} pts  {v['front']}/{v['side']}/{v['rear']} BS{v['BS']} {'+'.join(v['type'])}")
            else:
                p=next(p for p in u['profiles'] if p['name']==c['ref'][1]); res[c['id']]=p
                print(f"  {c['id']:16s} {p['points']:>4} pts  "+' '.join(f"{k}{p[k]}" for k in K))
        print('  steps:')
        for c in rows:
            if 'steps_from' not in c: continue
            a,b=res[c['steps_from']],res[c['id']]
            if g=='vehicles': d=[f"{k} {a[k]}->{b[k]}" for k in ('front','side','rear') if a[k]!=b[k]]
            else: d=[f"{k} {a[k]}->{b[k]}" for k in K if a[k]!=b[k]]
            print(f"    {c['steps_from']} -> {c['id']}: {b['points']-a['points']:+d} pts  ({', '.join(d) or 'same stats, different kit or rules'})")
