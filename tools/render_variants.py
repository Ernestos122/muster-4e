#!/usr/bin/env python3
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
"""Readable page for the game variants and extra missions: rules/combat-patrol, kill-team,
special-missions and campaigns -> bok/game-variants.md. Generic: renders whatever fields a rule has."""
import yaml, os, glob
R=ROOT+'bok/rules/'
order=['combat-patrol','kill-team','special-missions','campaigns']
docs=[(o,yaml.safe_load(open(R+o+'.yaml'))) for o in order if os.path.exists(R+o+'.yaml')]
title={}
for f in glob.glob(R+'*.yaml'):
    for r in (yaml.safe_load(open(f)) or {}).get('rules',[]): title[r['id']]=r['title']
SKIP={'id','title','page','summary','see_also','unclear','note','limits','special_rules'}
def cell(x): return '' if x is None else str(x).replace('|','/').replace('\n',' ')
def lab(k): return str(k).replace('_',' ').capitalize()
def table(cols,rows):
    out=['| '+' | '.join(lab(c) for c in cols)+' |','|'+'---|'*len(cols)]
    for r in rows:
        if isinstance(r,dict): r=[r.get(c) for c in cols]
        out.append('| '+' | '.join(cell(x) for x in r)+' |')
    return out
def flat(v):
    if isinstance(v,dict): return '; '.join(f"{lab(k)}: {flat(x)}" for k,x in v.items())
    if isinstance(v,list): return ', '.join(flat(x) for x in v)
    return title.get(v,str(v)) if isinstance(v,str) else str(v)
def block(k,v):
    o=[]
    if isinstance(v,dict) and 'columns' in v and 'rows' in v:
        if k!='table': o+=[f"**{lab(k)}**",'']
        return o+table(v['columns'],v['rows'])+['']
    if isinstance(v,list) and v and all(isinstance(x,dict) for x in v):
        cols=[]
        for x in v:
            for c in x:
                if c not in cols: cols.append(c)
        if len(cols)<=7: return [f"**{lab(k)}**",'']+table(cols,[[flat(x.get(c)) if x.get(c) is not None else '' for c in cols] for x in v])+['']
        return [f"**{lab(k)}**",'']+[f"- {flat(x)}" for x in v]+['']
    if isinstance(v,list): return ([f"**{lab(k)}**",''] if k!='points' else [])+[f"- {flat(x)}" for x in v]+['']
    if isinstance(v,dict):
        o=[f"**{lab(k)}**",'']
        for kk,vv in v.items():
            if isinstance(vv,(dict,list)) and not (isinstance(vv,list) and all(not isinstance(x,(dict,list)) for x in vv)):
                o+=block(kk,vv)
            else: o.append(f"- {lab(kk)}: {flat(vv)}")
        return o+['']
    return [f"**{lab(k)}:** {v}",'']
L=['# Warhammer 40,000 4th edition: game variants, special missions and campaigns','',
   'Combat Patrol, Kill-team, the Special, Battle, Raid and Breakthrough missions, and the campaign rules of the 2004 rulebook, summarised in plain words. The page number points to the full rule in the printed book. Generated from the YAML in `rules/`.','',
   '## Contents','']+[f"- {d['chapter']['title']} (pp. {d['chapter']['source']['pages']})" for _,d in docs]+['']
for o,d in docs:
    ch=d['chapter']; L+=[f"## {ch['title']}",'',f"*Rulebook pp. {ch['source']['pages']}*",'']
    if ch.get('sequence'):
        L+=['**Sequence**','']+[f"{i}. {title.get(s['rule'],s['rule'])}"+(' ('+', '.join(title.get(a,a) for a in s['also'])+')' if s.get('also') else '') for i,s in enumerate(ch['sequence'],1)]+['']
    for r in d['rules']:
        L+=[f"### {r['title']}",'',f"{r['summary']} *(p. {r['page']})*",'']
        for k,v in r.items():
            if k in SKIP or v in (None,[],{}): continue
            L+=block(k,v)
        if r.get('special_rules'): L+=['Special rules: '+', '.join(title.get(x,str(x)) for x in r['special_rules'])+'.','']
        if r.get('note'): L+=[('Unclear: ' if r.get('unclear') else 'Note: ')+str(r['note']),'']
        sa=[title[x] for x in r.get('see_also',[]) if x in title]
        if sa: L+=['See also: '+', '.join(sa)+'.','']
open(ROOT+'bok/game-variants.md','w').write('\n'.join(L)+'\n')
print(len(L),'lines from',[o for o,_ in docs])
