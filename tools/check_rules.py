import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import yaml, glob, sys, os
ids={}; refs=[]; n=0
for f in sorted(glob.glob(ROOT+'bok/rules/*.yaml')):
    d=yaml.safe_load(open(f)); ch=d['chapter']; cnt=0
    for s in ch.get('sequence',[]):
        refs.append((f,'chapter',s['rule'])); refs+= [(f,'chapter',x) for x in s.get('also',[])]
    for r in d['rules']:
        cnt+=1
        assert r['id'].startswith(ch['id']+'.'), (f,r['id'])
        assert 'summary' in r and 'page' in r and 'title' in r, r['id']
        if r['id'] in ids: print('DUP',r['id'])
        ids[r['id']]=f
        refs+=[(f,r['id'],x) for x in r.get('see_also',[])]
    n+=cnt; print(f"{os.path.basename(f):36s} {cnt:3d} rules  pages {ch['source']['pages']}")
print('total rules:',n)
bad=[(a,b) for _,a,b in refs if b not in ids and not b.endswith('.*')]
print('dangling refs:',len(bad))
for a,b in bad: print('  ',a,'->',b)
