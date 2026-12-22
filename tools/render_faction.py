import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import yaml, glob, os, sys
try:
    LABELS={k:v['source_label'] for k,v in yaml.safe_load(open(ROOT+'bok/lists.yaml'))['lists'].items()}
except Exception:
    LABELS={}
B=ROOT+'bok/'
def nm(i): return str(i).replace('-',' ')
def pts(p): return '/'.join(str(x) for x in p) if isinstance(p,list) else str(p)
def who_txt(who):
    if who is None: return ''
    if who=='all': return 'Whole squad'
    if who=='any': return 'Any model'
    if isinstance(who,dict):
        if 'models' in who: return f"Up to {who['models']} model{'s' if who['models']!=1 else ''}"+(f" ({who['ratio']})" if who.get('ratio') else '')
        if 'named' in who: return str(who['named'])
        return ', '.join(f"{k} {v}" for k,v in who.items())
    return str(who)
def ch_txt(x):
    if not isinstance(x,dict): return nm(x)
    n=x.get('item') or x.get('power') or x.get('unit') or (str(x.get('rule','')).split('.')[-1]) or ''
    if x.get('items'): n=' and '.join(nm(i) for i in x['items'])
    c=x.get('points')
    return nm(n)+(f" +{pts(c)}" if c not in (None,0,'') else '')
def opt_line(op):
    w=who_txt(op.get('who')); k=op.get('kind'); c=op.get('choices')
    if 'points_per_model' in op and op['points_per_model']: cost=f"+{pts(op['points_per_model'])} pts per model"
    elif op.get('points'): cost=f"+{pts(op['points'])} pts"
    elif 'points' in op or 'points_per_model' in op: cost='free'
    else: cost=''
    if op.get('text'): d=str(op['text'])
    elif k=='armoury': d='may take items from the Armoury' if not op.get('allowed') else 'vehicle upgrades: '+', '.join(nm(x) for x in op['allowed'])
    elif k=='retinue' and c: d='may lead a '+' or '.join(ch_txt(x) for x in c)
    elif c: d=('one of: ' if len(c)>1 else '')+'; '.join(ch_txt(x) for x in c)
    elif k=='upgrade' and op.get('becomes'): d=f"becomes {op['becomes']}"+(f" with {', '.join(nm(x) for x in op['takes'])}" if op.get('takes') else '')
    elif op.get('sets_points_per_model'): d=f"remove {', '.join(nm(x) for x in op.get('gives_up',[]))}; cost becomes {op['sets_points_per_model']} pts per model"
    elif op.get('takes'): d=(f"replace {', '.join(nm(x) for x in op['gives_up'])} with " if op.get('gives_up') else 'add ')+', '.join(nm(x) for x in op['takes'])
    else: d=nm(op.get('id','option'))
    extra=[]
    if op.get('requires'): extra.append('requires '+', '.join(f"{a.replace('_',' ')} {b}" for a,b in op['requires'].items()))
    if op.get('effect'): extra.append(str(op['effect']))
    if op.get('army_limit'): extra.append(f"{op['army_limit']} per detachment")
    if op.get('note'): extra.append(str(op['note']))
    return (w+': ' if w else '')+d+(f" ({cost})" if cost and not (c and k!='skill') else '')+('. '+'; '.join(extra) if extra else '')
for fd in sorted(glob.glob(B+'factions/*/')):
    L=lambda n: yaml.safe_load(open(fd+n)) if os.path.exists(fd+n) else {}
    fac=L('faction.yaml'); f=fac['faction']; arm=L('armoury.yaml'); wp=L('weapons.yaml'); wg=L('wargear.yaml'); ps=L('psychic.yaml')
    o=[f"# {f['name']}: {f.get('source_label') or LABELS.get(f.get('id'),'army list')}",'',f"A period army list for play under the 4th edition rules. Source: {f['source']['book']}. Strategy Rating {f.get('strategy_rating','?')}. Generated from the YAML in this folder; `p.` is the printed page.",'','## Army special rules','']
    for r in fac.get('army_rules',[]):
        o+=[f"**{r.get('title',r.get('id'))}**"+(f" (p. {r['page']})" if r.get('page') else '')+f". {r.get('summary','')}"]+[f"- {p}" for p in (r.get('points') or []) if isinstance(p,str)]+['']
    order=['HQ','Elites','Troops','Fast Attack','Heavy Support','Transport']
    units=[]
    for fn in sorted(glob.glob(fd+'units-*.yaml'))+[fd+'transports.yaml']:
        if os.path.exists(fn): units+=(yaml.safe_load(open(fn)) or {}).get('units',[])
    for slot in order:
        us=[u for u in units if u.get('slot')==slot]
        if not us: continue
        o+=[f"## {slot}",'']
        for u in us:
            o+=[f"### {u.get('title') or u['name']}"+(f" ({u['limit']})" if u.get('limit') else '')+f" (p. {u.get('page','?')})",'']
            if u.get('profiles'):
                o+=['| | Pts | WS | BS | S | T | W | I | A | Ld | Sv |','|---|---|---|---|---|---|---|---|---|---|---|']
                o+=[f"| {p.get('name','')} | {p.get('points','')}{'+' if p.get('points_note') else ''} | "+' | '.join(str(p.get(k,'-')) for k in ['WS','BS','S','T','W','I','A','Ld','Sv'])+' |' for p in u['profiles']]+['']
            if u.get('vehicle'):
                v=u['vehicle']; w=[k for k in ['WS','S','I','A'] if k in v]
                o+=['| Pts | Front | Side | Rear | BS |'+''.join(f' {k} |' for k in w)+' Type |','|---|---|---|---|---|'+'---|'*len(w)+'---|',
                    f"| {v.get('points','')} | {v.get('front','')} | {v.get('side','')} | {v.get('rear','')} | {v.get('BS','')} |"+''.join(f" {v[k]} |" for k in w)+f" {', '.join(v.get('type') or [])} |",'']
                ex=[f"{k.replace('_',' ').capitalize()}: {v[k]}" for k in ['crew','transport_note','transport','fire_points','access_points'] if k in v and not (k=='transport' and 'transport_note' in v)]
                if ex: o+=['; '.join(ex)+'.','']
            if u.get('slot_note'): o+=[u['slot_note'],'']
            if u.get('size',{}).get('text'): o+=[f"Squad: {u['size']['text']}.",'']
            eq=', '.join(nm(e) for e in (u.get('equipment') or []))
            for e in (u.get('equipment_exceptions') or []): eq+=f"; {e.get('who','')}: "+', '.join(nm(x) for x in e.get('equipment',[]))
            if eq: o+=[f"Equipment: {eq}.",'']
            if u.get('options'):
                o.append('Options:')
                for op in u['options']:
                    try: o.append('- '+opt_line(op))
                    except Exception: o.append('- '+str(op.get('id','option'))+': '+'; '.join(f"{k} {v}" for k,v in op.items() if k not in ('id','kind')))
                o.append('')
            if u.get('transport'): o+=['Transport: '+'; '.join(nm(t.get('unit','') if isinstance(t,dict) else t)+(f" (squad of {t['requires']['size_max']} or fewer)" if isinstance(t,dict) and (t.get('requires') or {}).get('size_max') else '') for t in u['transport'])+'.','']
            for r in (u.get('unit_rules') or []): o+=[f"**{r.get('title',r.get('id'))}.** {r.get('summary','')}"]+[f"- {p}" for p in (r.get('points') or []) if isinstance(p,str)]+['']
            for n in (u.get('notes') or []): o.append(f"- {n}")
            if u.get('notes'): o.append('')
    if arm and 'relics_and_artefacts' not in arm:
        o+=['## Armoury','']
        for k,v in arm.items():
            if isinstance(v,dict) and isinstance(v.get('items'),list): v=v['items']
            if isinstance(v,list) and v and isinstance(v[0],dict) and 'name' in v[0]:
                o+=[f"**{k.replace('_',' ').capitalize()}:** "+'; '.join(f"{i['name']} {pts(i.get('points','?'))}" for i in v)+'.','']
    if arm and 'relics_and_artefacts' in arm:
        o+=['## Armoury',f"*p. {arm['page']}*",'','Up to two weapons, only one of them two-handed. Up to 100 points of wargear per model, no item twice. Models in Terminator armour may only take items marked T. Where two costs are shown, the first is for models with 2 or more Wounds and the second for models with 1 Wound.','']
        for k,t in [('single_handed_weapons','Single-handed weapons'),('two_handed_weapons','Two-handed weapons'),('wargear','Wargear'),('vehicle_upgrades','Vehicle upgrades')]:
            o+=[f"**{t}:** "+'; '.join(f"{i['name']}{' (T)' if i.get('terminator') else ''} {pts(i['points'])}"+(f" [{i['only']} only]" if i.get('only') else '') for i in arm[k])+'.','']
        ra=arm['relics_and_artefacts']; o+=[f"**Relics and artefacts** ({ra['limit_text']}): "+'; '.join(f"{i['name']}{' (T)' if i.get('terminator') else ''} {pts(i['points'])}"+(f" [{i['only']} only]" if i.get('only') else '') for i in ra['items'])+'.','']
    if wp and isinstance(wp.get('ranged'),list):
        o+=['## Weapons','','| Weapon | Range | S | AP | Type |','|---|---|---|---|---|']
        def row(n,w): return f"| {n} | {str(w.get('range','?'))+(chr(34) if isinstance(w.get('range'),int) else '')} | {w.get('S') if w.get('S') is not None else 'n/a'} | {w.get('AP') if w.get('AP') is not None else 'n/a'} | {w.get('type','?')}"+''.join(', '+str(t).split('.')[-1].replace('-',' ').capitalize() for t in (w.get('traits') or []))+' |'
        for w in wp['ranged']+(wp.get('ordnance') or []):
            if 'modes' in w: o+=[row(f"{w['name']} ({m['name']})",m) for m in w['modes']]
            else: o.append(row(w['name'],w))
        o.append('')
    if wg:
        o+=['## Wargear','']
        for k,v in wg.items():
            if isinstance(v,list) and v and isinstance(v[0],dict) and 'name' in v[0]:
                if k!='items': o+=['',f"### {k.replace('_',' ').capitalize()}",'']
                o+=[f"- **{i['name']}**"+(f" (p. {i['page']})" if i.get('page') else '')+f": {i.get('summary','(no rules text in the scan)')}" for i in v]
        o.append('')
    if ps and isinstance(ps.get('powers'),list):
        o+=['## Psychic powers','']+[f"- {r}" for r in (ps.get('rules') or []) if isinstance(r,str)]+['']
        for p in ps['powers']:
            c=p.get('cost', p.get('points','')); cs=(('free' if c[0]==0 else f"+{c[0]} pts")+(f", second power +{c[1]} pts" if len(c)>1 and c[1] else '')) if isinstance(c,list) and c else (f"{c} pts" if isinstance(c,(int,str)) and c!='' else '')
            o.append(f"- **{p.get('name',p.get('id'))}**"+(f" ({cs})" if cs else '')+f": {p.get('summary','')}")
        o.append('')
    scs=[]
    for fn in ('scenario.yaml','scenarios.yaml'):
        d=L(fn) or {}
        if isinstance(d.get('scenario'),dict): scs.append(d['scenario'])
        scs+=[x for x in (d.get('scenarios') or []) if isinstance(x,dict)]
    if scs:
        o+=['## Missions and scenarios','']
        for sc in scs:
            o+=[f"### {sc.get('name',sc.get('id'))}"+(f" (p. {sc['page']})" if sc.get('page') else ''),'']
            if sc.get('based_on'): o+=[f"Based on: {sc['based_on']}.",'']
            if sc.get('when'): o+=[f"When to use: {sc['when']}",'']
            if sc.get('summary'): o+=[sc['summary'],'']
            for key,head in (('setup','Set-up'),('objectives','Objectives'),('trails','Trails')):
                if isinstance(sc.get(key),list): o+=[f"**{head}**",'']+[f"- {x}" for x in sc[key] if isinstance(x,str)]+['']
            for key,head in (('game_length','Game length'),('campaign','Campaign')):
                if sc.get(key): o+=[f"**{head}:** {sc[key]}",'']
    if isinstance(fac.get('errata'),list):
        o+=['## Errata applied','']+[f"- **{nm(e.get('item',''))}**: {e.get('corrected','')} (was: {e.get('printed','')})" for e in fac['errata'] if isinstance(e,dict)]+['']
    out=fd+f"{f['id']}.md"; open(out,'w').write('\n'.join(o)+'\n'); print(out,len(o),'lines')
