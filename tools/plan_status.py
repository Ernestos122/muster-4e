import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import yaml
P=ROOT+'bok/'
d=yaml.safe_load(open(P+'plan.yaml'))
mark={'done':'[x]','in_progress':'[~]','todo':'[ ]','blocked':'[!]'}
tot=done=0; L=[f"# {d['project']}: plan and progress",'',f"Baseline: {d['baseline']}.  ",f"Last updated: {d['updated']}.",'',
 'Legend: `[x]` done, `[~]` in progress, `[ ]` to do, `[!]` blocked. Generated from `plan.yaml`.','']
rows=[]; body=[]
for ph in d['phases']:
    u=ph['units']; n=len(u); k=sum(1 for x in u if x['status']=='done'); tot+=n; done+=k
    rows.append(f"| {ph['id']} | {ph['title']} | {k} / {n} |")
    body+=[f"## Phase {ph['id']}: {ph['title']} ({k}/{n})",'']
    for x in u:
        s=f"- {mark[x['status']]} **{x['id']}** {x['title']}"
        if x.get('pages'): s+=f" ({x['pages']})"
        body.append(s)
        if x.get('next'): body.append(f"  - Next: {x['next']}")
        if x.get('note'): body.append(f"  - Note: {x['note']}")
    body.append('')
nxt=next((x for ph in d['phases'] for x in ph['units'] if x['status']=='in_progress'),None) or next((x for ph in d['phases'] for x in ph['units'] if x['status']=='todo'),None)
L+=[f"**Overall: {done} of {tot} units done.** Next up: **{nxt['id']}** {nxt['title']}.",'','| Phase | What | Done |','|---|---|---|']+rows+['']+body
L+=['## Open questions','']+[f"- {q}" for q in d['open_questions']]+['','## Decisions so far','']+[f"- {q}" for q in d['decisions']]
L+=['','## How to resume','']+[f"{i}. {s}" for i,s in enumerate(d['resume'],1)]+['','## Log','']+[f"- {q}" for q in d['log']]
open(P+'PLAN.md','w').write('\n'.join(L)+'\n'); print(f"{done}/{tot} units done; next {nxt['id']}")
