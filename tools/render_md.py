import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import yaml, os
R=ROOT+'bok/rules/'
order=['basics','movement-phase','shooting-phase','weapons','assault-phase','morale','characters','unit-types','vehicles','universal-special-rules','organising-a-battle']
docs=[yaml.safe_load(open(R+o+'.yaml')) for o in order]
title={r['id']:r['title'] for d in docs for r in d['rules']}
def cell(x): return '' if x is None else str(x).replace('|','/')
def table(cols,rows):
    out=['| '+' | '.join(c.replace('_',' ').capitalize() for c in cols)+' |','|'+'---|'*len(cols)]
    for r in rows: out.append('| '+' | '.join(cell(x) for x in r)+' |')
    return out
L=['# Warhammer 40,000 4th edition: core rules reference','',
   'A streamlined digest of the 2004 rulebook, written for the 4th edition conversion project. Each entry is a summary in plain words; the page number points to the full rule in the printed book. Generated from the YAML files in `bok/rules/`.','']
L+=['## Contents','']+[f"- [{d['chapter']['title']}](#{d['chapter']['title'].lower().replace(' ','-').replace('&','')}) (pp. {d['chapter']['source']['pages']})" for d in docs]+['']
for d in docs:
    ch=d['chapter']; L+=[f"## {ch['title']}",'',f"*Rulebook pp. {ch['source']['pages']}*",'']
    if 'sequence' in ch:
        L+=['**Sequence**','']+[f"{i}. {title[s['rule']]}"+(' ('+', '.join(title[a] for a in s['also'])+')' if s.get('also') else '') for i,s in enumerate(ch['sequence'],1)]+['']
    if 'summary_table' in d: L+=table(d['summary_table']['columns'],d['summary_table']['rows'])+['']
    for r in d['rules']:
        star=' \\*' if r.get('lost_when_mixed') else ''
        L+=[f"### {r['title']}{star}",'',f"{r['summary']} *(p. {r['page']})*",'']
        if r.get('points'): L+=[f"- {p}" for p in r['points']]+['']
        if 'formula' in r: L+=table(['when','roll needed'],[[f['when'],f['need']] for f in r['formula']])+['']
        if 'modifiers' in r: L+=table(['weapon','effect'],[[m['weapon'],m['effect']] for m in r['modifiers']])+['']
        if 'chart' in r: L+=table(['category','compulsory','maximum'],[[s['category'],s['compulsory'],s['maximum']] for s in r['chart']['slots']])+['']
        if 'table' in r: L+=table(r['table']['columns'],r['table']['rows'])+['']
        if 'tables' in r:
            for name,rows in r['tables'].items(): L+=[f"**{name.replace('_',' ').capitalize()} hit**",'']+table(['D6','result'],rows)+['']
        exs=r.get('examples') or ([r['example']] if 'example' in r else [])
        for e in exs: L+=['Example profile: '+', '.join(f"{k} {v}" for k,v in e.items() if v is not None),'']
        if r.get('note'): L+=[f"Note: {r['note']}",'']
        sa=[title[x] for x in r.get('see_also',[]) if x in title]
        if sa: L+=['See also: '+', '.join(sa)+'.','']
    if d['chapter']['id']=='usr': L+=['\\* Lost when an independent character without the rule joins the unit, or a character with it joins a unit without it.','']
open(ROOT+'bok/core-rules-reference.md','w').write('\n'.join(L))
print(len(L),'lines',sum(len(x) for x in L),'chars')
