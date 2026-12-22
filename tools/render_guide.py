#!/usr/bin/env python3
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
"""Check the learn-to-play guide against the rules and army lists, then write
bok/learn-to-play.md (readable) and data/guide.js (for the app). Run tools/build_data.py first.
usage: python3 tools/render_guide.py"""
import yaml, json, glob, os, sys
B=ROOT+'bok/'; S=ROOT+'data/'
G=yaml.safe_load(open(B+'guide/learn-to-play.yaml'))
RULES={}
for f in glob.glob(B+'rules/*.yaml'):
    for r in yaml.safe_load(open(f)).get('rules') or []: RULES[r['id']]=r
bad=[]
def steps():
    for part in G['parts']:
        for ph in part.get('phases') or [part]:
            for st in ph['steps']: yield part, ph, st
for part,ph,st in steps():
    for r in st.get('rules') or []:
        if r not in RULES: bad.append(f"{st['id']}: no rule {r}")
# ---- the worked example: profiles and weapons must match the army lists
ex=G['example']; L={}
def lst(i):
    if i not in L: t=open(S+f'lists/{i}.js').read(); L[i]=json.loads(t[t.index('\n')+1:t.rindex(');')])
    return L[i]
for s in ex['sides']:
    u=next((x for x in lst(s['list'])['units'] if x['id']==s['unit']),None)
    p=next((x for x in (u or {}).get('profiles') or [] if x['name']==s['profile']),None)
    if not p: bad.append(f"example: no profile {s['profile']} in {s['list']}/{s['unit']}"); continue
    for k in ('WS','BS','S','T','I','A','Ld'):
        if p[k]!=s[k]: bad.append(f"example: {s['name']} {k} is {p[k]} in the list, {s[k]} in the guide")
    if str(p['Sv'])!=f"{s['Sv']}+": bad.append(f"example: {s['name']} save is {p['Sv']} in the list")
    if s['weapon'] not in (u.get('equipment') or []): bad.append(f"example: {s['unit']} does not carry {s['weapon']}")
for wid,w in ex['weapons'].items():
    d=lst(w['list'])['weapons'].get(wid) or {}
    for k in ('range','S','AP','type'):
        if d.get(k)!=w[k]: bad.append(f"example: {wid} {k} is {d.get(k)} in the list, {w[k]} in the guide")
for b in ex['beats']:
    for r in b.get('rules') or []:
        if r not in RULES: bad.append(f"example: no rule {r}")
    ar=b.get('army_rule')
    if ar:
        hit=next((x for x in lst(ar['list'])['army_rules'] if x.get('id')==ar['id']),None)
        if not hit: bad.append(f"example: no army rule {ar['id']}")
        else: ar.update(title=hit['title'],summary=hit.get('summary',''))
if bad: print('\n'.join(bad)); sys.exit(1)
# ---- the scores, from the rules' own formulas
def to_hit(bs): return max(2,7-bs)                                   # shooting.roll-to-hit
def to_wound(s,t):                                                   # shooting.roll-to-wound
    d=s-t; return 2 if d>=2 else 3 if d==1 else 4 if d==0 else 5 if d==-1 else 6 if d>=-3 else None
def ws_hit(a,o): return 3 if a>o else 4 if o<=2*a else 5             # assault.to-hit
def save(sv,ap=None,cap=None):                                       # shooting.saves; assault.special-attacks for the cap
    if ap is not None and ap<=sv: return None
    return max(sv,cap) if cap else sv
for b in ex['beats']:
    r=b.get('roll')
    if not r: continue
    a,t=ex['sides'][r['by']],ex['sides'][r['at']]
    if r['kind']=='shoot':
        w=ex['weapons'][r['weapon']]; r.update(dice=r['shots'],hit=to_hit(a['BS']),wound=to_wound(w['S'],t['T']),save=save(t['Sv'],w['AP']),
            why=[f"{a['name']} BS {a['BS']}: hits on {to_hit(a['BS'])}+",f"{w['name']} Strength {w['S']} against Toughness {t['T']}: wounds on {to_wound(w['S'],t['T'])}+",
                 f"AP {w['AP']} against a {t['Sv']}+ save: "+("no armour save" if save(t['Sv'],w['AP']) is None else f"saved on {t['Sv']}+")])
    else:
        sv=save(t['Sv'],cap=r.get('save_cap'))
        r.update(dice=r['attacks'],hit=ws_hit(a['WS'],t['WS']),wound=to_wound(a['S'],t['T']),save=sv,
            why=[f"WS {a['WS']} against WS {t['WS']}: hits on {ws_hit(a['WS'],t['WS'])}+",f"Strength {a['S']} against Toughness {t['T']}: wounds on {to_wound(a['S'],t['T'])}+",
                 f"{t['name']} save {t['Sv']}+"+(f", limited to {sv}+ by the weapon" if r.get('save_cap') and sv!=t['Sv'] else '')])
    r['saver']=t['name']
    p=r['dice']*(7-r['hit'])/6*(7-r['wound'])/6*(1 if r['save'] is None else (r['save']-1)/6); r['average']=round(p,1)
open(S+'guide.js','w').write('MUSTER_DATA("guide",\n'+json.dumps(G,ensure_ascii=False,indent=1)+'\n);\n')
# ---- readable copy
T=lambda r: RULES[r]['title']
o=[f"# {G['guide']['title']}: {G['guide']['edition']}",'',G['guide']['intro'],'','Every step lists the rules it rests on; look them up in `rules/` or in the rules reference.','']
n=0
for part in G['parts']:
    o+=[f"## {part['title']}",'',part.get('blurb',''),'']
    for ph in part.get('phases') or [part]:
        if ph is not part: o+=[f"### {ph['title']}",'']+([ph['blurb'],''] if ph.get('blurb') else [])
        for st in ph['steps']:
            n+=1; o+=[f"**{n}. {st['title']}.** {st['do']}",'']+[f"- {d}" for d in st.get('detail') or []]
            if st.get('first_game'): o.append(f"- *First game:* {st['first_game']}")
            o+=['',"Rules: "+'; '.join(f"{T(r)} (`{r}`, p. {RULES[r].get('page')})" for r in st['rules']),'']
o+=[f"## {ex['title']}",'',ex['intro'],'','| | WS | BS | S | T | I | A | Ld | Sv |','|---|---|---|---|---|---|---|---|---|']
o+=[f"| {s['models']} x {s['name']} | {s['WS']} | {s['BS']} | {s['S']} | {s['T']} | {s['I']} | {s['A']} | {s['Ld']} | {s['Sv']}+ |" for s in ex['sides']]
o+=['']+[f"- {w['name']}: range {w['range']}\", Strength {w['S']}, AP {w['AP']}, {w['type']}" for w in ex['weapons'].values()]+['']
for b in ex['beats']:
    o+=[f"**{b['title']}.** {b['text']}",'']
    r=b.get('roll')
    if r: o+=[f"- {r['dice']} dice. "+'. '.join(r['why'])+f". On average about {r['average']} models are lost.",'']
    if b.get('after'): o+=[b['after'],'']
    if b.get('army_rule'): o+=[f"Army rule in play: {b['army_rule']['title']}. {b['army_rule']['summary']}",'']
open(B+'learn-to-play.md','w').write('\n'.join(o)+'\n')
print(f"guide: {n} steps, {len(ex['beats'])} example beats, {len({r for _,_,s in steps() for r in s['rules']})} rules linked")
