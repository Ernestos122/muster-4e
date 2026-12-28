#!/usr/bin/env python3
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
"""Build the data files for the preview site from the BOK YAML.
usage: python3 tools/build_data.py   -> data/rules.js, data/lists.js, data/lists/<id>.js

The files are plain scripts (MUSTER_DATA("name", {...})) and not .json, so that index.html also works when it is
opened straight from a folder, where a browser will not fetch() local files."""
import yaml, json, glob, os, copy
B=ROOT+'bok/'; OUT=ROOT+'data/'; 
L=lambda p: yaml.safe_load(open(p)) if os.path.exists(p) else {}
# ---- core rules: one record per line
order=['the-turn','models-and-units','movement','shooting','assault','morale','characters','unit-types','vehicles','weapons','universal-special-rules','organising-a-battle','combat-patrol','kill-team','special-missions','campaigns']
files={os.path.basename(f)[:-5]:f for f in glob.glob(B+'rules/*.yaml')}
names=[n for n in order if n in files]+sorted(n for n in files if n not in order)
recs=[]
for n in names:
    d=L(files[n]); ch=d.get('chapter',{})
    for r in d.get('rules',[]):
        rec={'id':r['id'],'chapter':ch.get('title',n),'title':r['title'],'page':r.get('page'),'summary':r.get('summary','')}
        for k,v in r.items():
            if k in ('id','title','page','summary') or v in (None,[],{}): continue
            rec.setdefault('more',{})[k]=v
        recs.append(rec)
os.makedirs(OUT,exist_ok=True)
open(OUT+'rules.js','w').write('MUSTER_DATA("rules",\n[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in recs)+'\n]\n);\n')
# ---- every stand-alone list, one file each (supplements need their parent merged in: later)
def put(name, text):
    os.makedirs(os.path.dirname(OUT+name), exist_ok=True)
    open(OUT+name+'.js','w').write(f'MUSTER_DATA({json.dumps(name)},\n{text}\n);\n')
def ids_in(d, want):
    """every dict with an id inside the top-level lists of a file, tagged with its group"""
    out={}
    for g,v in (d or {}).items():
        if isinstance(v,list):
            for x in v:
                if isinstance(x,dict) and 'id' in x and want(x): x=dict(x); x['group']=g; out.setdefault(x['id'],x)
    return out
def num(v):
    if isinstance(v,(int,float)): return v
    if isinstance(v,str):
        try: return float(v.replace('+','')) if '.' in v else int(v.replace('+',''))
        except ValueError: return None
    return None
def own(lid):
    """what a list's own folder holds, before any parent is merged in"""
    A=B+f'factions/{lid}/'; top=L(A+'faction.yaml'); units=[]
    files=['units-hq.yaml','units-special-characters.yaml','units-elites.yaml','units-troops.yaml','units-fast-attack.yaml','units-heavy-support.yaml','transports.yaml']
    files+=[os.path.basename(f) for f in sorted(glob.glob(A+'units-*.yaml')) if os.path.basename(f) not in files]
    for f in files:
        for u in L(A+f).get('units') or []:
            if not isinstance(u,dict) or 'id' not in u or not u.get('slot'): continue
            for p in u.get('profiles') or []:
                if isinstance(p,dict) and isinstance(p.get('points'),str): p['upgrade_cost']=p.get('upgrade_cost',num(p['points'])); p['points']=None
            u.pop('title',None); units.append(u)
    wp=L(A+'weapons.yaml'); wg=L(A+'wargear.yaml'); arm=L(A+'armoury.yaml'); ps=L(A+'psychic.yaml')
    weapons=ids_in(wp,lambda x: 'range' in x or 'S' in x or 'core' in x or 'modes' in x)   # modes: psycannon, plasma standard/supercharge
    for t in wp.get('twin_linked_variants') or []:
        if not isinstance(t,str): continue
        b=t.replace('twin-linked-',''); base=weapons.get(b) or weapons.get(b[:-1]) or weapons.get(b.replace('bolters','bolter'))
        if base and t not in weapons: weapons[t]=dict(base,id=t,name='Twin-linked '+str(base.get('name',b)).lower(),twin=True)
    armoury={g:[x for x in v if isinstance(x,dict) and 'id' in x and (isinstance(x.get('points'),(int,float,list)))] for g,v in (arm or {}).items() if isinstance(v,list)}
    armoury={g:v for g,v in armoury.items() if v}
    for g,v in armoury.items():
        for x in v: x.setdefault('name',x['id'].replace('-',' ').capitalize())
    return {'top':top,'faction':top.get('faction') or {},'army_rules':[r for r in top.get('army_rules') or [] if isinstance(r,dict)],'units':units,'weapons':weapons,
            'items':ids_in(wg,lambda x: True),'armoury':armoury,'armoury_rules':arm.get('rules') if isinstance(arm.get('rules'),dict) else {},'psychic':[x for x in ps.get('powers') or [] if isinstance(x,dict)]}

# change keys the merge applies; anything else a supplement records stays as a note on the unit
APPLIED={'name','slot','limit','limit_added','limit_removed','rules_added','rules_removed','options_added','options_removed','options_changed','transport_added','transport_removed',
         'transport_changed','vehicle','vehicle_changed','vehicle_added','profiles','profiles_replace','profiles_removed','profile_changes','points','size','squad_points','equipment','equipment_added'}
INFO={'differs','vehicle_checked','profiles_checked','points_note','limit_note','slot_note','transport_note','points_change','rules_not_printed','slot_unclear','limit_unclear'}
def by_id(lst): return {x['id']:x for x in lst or [] if isinstance(x,dict) and 'id' in x}
def inherit(u, base, log):
    """a supplement's entry laid over its parent's entry"""
    out=copy.deepcopy(base); ch=u.get('changes') if isinstance(u.get('changes'),dict) else {}
    out['id']=u['id']; out['based_on']=base.get('name')
    for k in ('name','slot','page','limit','special_character','unique','unit_type','profiles','size','equipment','options','rules','vehicle','notes','unclear'):
        if k in u: out[k]=u[k]
    for k in ('name','slot','size','squad_points','equipment'):
        if k in ch and isinstance(ch[k],(str,int,dict,list)): out[k]=ch[k]
    if 'limit' in ch: out['limit']=ch['limit']
    if ch.get('limit_added'): out['limit']=ch['limit_added']
    if ch.get('limit_removed'): out.pop('limit',None)
    out['rules']=[r for r in out.get('rules') or [] if r not in (ch.get('rules_removed') or [])]+[r for r in ch.get('rules_added') or [] if r not in (out.get('rules') or [])]
    opts=[copy.deepcopy(o) for o in out.get('options') or [] if isinstance(o,dict)]
    gone=ch.get('options_removed') if isinstance(ch.get('options_removed'),list) else []
    gone={(g.get('id') or g.get('option')) if isinstance(g,dict) else g for g in gone}
    opts=[o for o in opts if o.get('id') not in gone]
    for c in ch.get('options_changed') or []:
        if not isinstance(c,dict) or 'id' not in c: continue
        hit=next((o for o in opts if o.get('id')==c['id']),None)
        if hit is None: log.append(f"{u['id']}: changed option {c['id']} is not in the parent entry"); continue
        hit.update({k:v for k,v in c.items() if k!='note'})
    have={o.get('id') for o in opts}
    for c in ch.get('options_added') or []:
        if isinstance(c,dict) and 'id' in c: opts=[o for o in opts if o.get('id')!=c['id']]+[c]
    out['options']=opts
    tr=[t for t in out.get('transport') or [] if isinstance(t,dict)] if isinstance(out.get('transport'),list) else []
    rem={(t.get('unit') if isinstance(t,dict) else t) for t in ch.get('transport_removed') or []}
    tr=[t for t in tr if t.get('unit') not in rem]
    for t in (ch.get('transport_changed') or [])+(ch.get('transport_added') or []):
        if isinstance(t,dict) and t.get('unit'): tr=[x for x in tr if x.get('unit')!=t['unit']]+[t]
    if tr or isinstance(out.get('transport'),list): out['transport']=tr
    for k in ('vehicle','vehicle_changed','vehicle_added'):
        if isinstance(ch.get(k),dict) and isinstance(out.get('vehicle'),dict): out['vehicle'].update(ch[k])
    if isinstance(ch.get('profiles'),list) and all(isinstance(p,dict) for p in ch['profiles']): out['profiles']=copy.deepcopy(ch['profiles'])
    ps=out.get('profiles') or []
    for r in ch.get('profiles_replace') or []:
        if not isinstance(r,dict): continue
        r=dict(r); old=r.pop('replaces',None); i=next((i for i,p in enumerate(ps) if p.get('name') in (old,r.get('name'))),None)
        if i is None:
            if old: log.append(f"{u['id']}: profile {old} to replace is not in the parent entry")
            ps.append(r)
        else: ps[i]=r
    ps[:]=[p for p in ps if p.get('name') not in (ch.get('profiles_removed') or [])]
    for c in ch.get('profile_changes') or []:
        if isinstance(c,dict):
            for p in ps:
                if p.get('name')==c.get('name'): p.update({k:v for k,v in c.items() if k in ('points','WS','BS','S','T','W','I','A','Ld','Sv')})
    if isinstance(ch.get('points'),dict):
        for p in ps:
            if isinstance(ch['points'].get(p.get('name')),(int,float)): p['points']=ch['points'][p['name']]
        vals=[v for k,v in ch['points'].items() if k!='was' and isinstance(v,(int,float))]
        if isinstance(out.get('vehicle'),dict) and len(vals)==1 and not any(p.get('name') in ch['points'] for p in ps): out['vehicle']['points']=vals[0]
    for p in ps:
        if isinstance(p.get('points'),str): p['upgrade_cost']=p.get('upgrade_cost',num(p['points'])); p['points']=None
    out['equipment']=list(out.get('equipment') or [])+[x for x in ch.get('equipment_added') or [] if isinstance(x,str)] if ch.get('equipment_added') else out.get('equipment')
    left=[k for k in ch if k not in APPLIED and k not in INFO]
    if left: out['not_applied']=left
    return out

BUILT={}
def build_list(lid):
    """build_one, plus the own units of each also_uses list (a converted chapter list borrows the converted Space Marine units)"""
    if lid in BUILT: return BUILT[lid]
    army=build_one(lid)
    for x in army['faction'].get('also_uses') or []:   # 'list' (all its own units) or {list: [unit ids]} (only those; [] = kit only)
        x,only=(x,None) if isinstance(x,str) else next(iter(x.items()))
        X=build_list(x); xown={u['id'] for u in own(x)['units'] if only is None or u['id'] in only}; have={u['id'] for u in army['units']}
        army['units']+=[dict(u,from_parent=X['faction'].get('name',x)) for u in X['units'] if u['id'] in xown and u['id'] not in have]
        army['weapons']={**X['weapons'],**army['weapons']}; army['items']={**X['items'],**army['items']}
        army['pool']={**{u['id']:u for u in X['units'] if u['id'] in xown},**army['pool']}
    BUILT[lid]=army; return army
def build_one(lid):
    """the full list as a player uses it: its own entries laid over its parent's, all the way up"""
    if lid in BUILT: return BUILT[lid]
    me=own(lid); fa=me['faction']; par=fa.get('parent'); log=[]
    if not par or not os.path.exists(B+f'factions/{par}/faction.yaml'):
        army={k:me[k] for k in ('faction','army_rules','units','weapons','items','armoury','armoury_rules','psychic')}; army['pool']={u['id']:u for u in me['units']}
        BUILT[lid]=army; return army
    P=build_list(par); lc=me['top'].get('list_changes') or {}; pool=dict(P['pool'])
    uses=lc.get('uses_parent_units'); removed=set(x for x in lc.get('removes_parent_units') or [] if isinstance(x,str))
    for k in ('replaced_parent_units','superseded_parent_units'):
        v=lc.get(k); removed|=set(v if isinstance(v,list) else (v or {}).keys()) if all(isinstance(x,str) for x in (v or [])) else set()
    keep=[u for u in P['units'] if (uses=='all' or u['id'] in (uses or [])) and u['id'] not in removed] if uses else []
    mine=[]; replaced=set()
    for u in me['units']:
        src=u.get('inherits')
        if isinstance(src,str):
            base=pool.get(src)
            if base is None: log.append(f"{u['id']}: parent entry {src} not found"); continue
            m=inherit(u,base,log)
            if u.get('replaces_parent') or u['id']==src: replaced.add(src)
        else:
            m=u
            if isinstance(u.get('replaces'),str): replaced.add(u['replaces'])
        mine.append(m)
    mine_ids={u['id'] for u in mine}
    units=[dict(u,from_parent=P['faction'].get('name',par)) if not u.get('from_parent') else u for u in keep if u['id'] not in replaced and u['id'] not in mine_ids]+mine
    for u in mine: pool[u['id']]=u
    arm={g:list(v) for g,v in P['armoury'].items()}
    for g,v in me['armoury'].items():
        ids={x['id'] for x in v}; arm[g]=[x for x in arm.get(g,[]) if x['id'] not in ids]+v
    rules=me['army_rules']+[r for r in P['army_rules'] if r.get('id') not in {x.get('id') for x in me['army_rules']}]
    army={'faction':dict(fa,built_on=P['faction'].get('name',par)),'army_rules':rules,'units':units,'weapons':{**P['weapons'],**me['weapons']},'items':{**P['items'],**me['items']},
          'armoury':arm,'armoury_rules':me['armoury_rules'] or P['armoury_rules'],'psychic':me['psychic']+[x for x in P['psychic'] if x.get('id') not in {y.get('id') for y in me['psychic']}],
          'pool':pool,'log':log}
    BUILT[lid]=army; return army
def firstnum(v):
    if isinstance(v,(int,float)): return v
    import re; m=re.match(r'\s*(\d+)',str(v or '')); return int(m.group(1)) if m else None
def army_choices(lid, army):
    """choices made once for the whole army, in one shape: [{id,title,max,options:[{id,title,points,cost_text,summary}],note}]"""
    A=B+f'factions/{lid}/'; top=L(A+'faction.yaml'); R={r['id']:r for r in army['army_rules'] if 'id' in r}; out=[]
    opt=lambda x,**kw: dict({'id':x.get('id'),'title':x.get('title') or x.get('name'),'summary':x.get('summary','')},**kw)
    t=L(A+'traits.yaml')
    if t.get('traits') and any(x.get('kind') for x in t['traits']):
        sysm=t.get('system') or {}
        for kind,title in (('advantage','Chapter Traits: advantages'),('drawback','Chapter Traits: drawbacks')):
            out.append({'id':'traits-'+kind,'title':title,'max':None,'options':[opt(x) for x in t['traits'] if x.get('kind')==kind],'note':sysm.get('summary','')+' What a trait changes in the list is not applied by the builder.'})
    elif t.get('traits'):
        txt=lambda c: ', '.join(f"+{v} per {k.replace('per_','').replace('_',' ')}" for k,v in (c or {}).items())
        out.append({'id':'trait','title':(t.get('system') or {}).get('title','Trait'),'max':1,'options':[opt(x,cost_text=txt(x.get('cost'))) for x in t['traits']],'note':(t.get('system') or {}).get('summary','')+' The per-model cost is not added to the total.'})
    d=L(A+'doctrines.yaml')
    if d.get('doctrines'):
        out.append({'id':'doctrines','title':'Regimental Doctrines','max':(d.get('system') or {}).get('doctrine_points',5),'options':[opt(x) for x in d['doctrines']],'note':(d.get('system') or {}).get('summary','')+' What a doctrine changes in the list is not applied by the builder.'})
    c=L(A+'craftworlds.yaml')
    if c.get('craftworlds'):
        out.append({'id':'craftworld','title':'Craftworld','max':1,'options':[opt(x) for x in c['craftworlds']],'note':(c.get('system') or {}).get('summary','')+' The limits of each variant are not applied by the builder.'})
    for ch in top.get('army_choices') or []:
        if not isinstance(ch,dict) or not ch.get('options'): continue
        os_=[]
        for o in ch['options']:
            rid=o if isinstance(o,str) else o.get('rule') or o.get('id'); r=R.get(rid,{})
            os_.append({'id':rid,'title':(r.get('title') or rid).split(': ',1)[-1],'summary':r.get('summary',''),'points':o.get('points') if isinstance(o,dict) else None})
        out.append({'id':ch.get('id'),'title':ch.get('title') or ch.get('id'),'max':ch.get('choose',1),'options':os_,'note':' '.join(str(x) for x in (ch.get('required_when') and 'Required when '+ch['required_when']+'.',ch.get('when'),ch.get('note')) if x)})
    return [g for g in out if g['options']]
def unit_extras(lid, army):
    """options a list prints once but that are bought unit by unit; and the vehicle a Looted Vehicle is"""
    top=L(B+f'factions/{lid}/faction.yaml')
    for o in (top.get('army_options') or [])+(top.get('army_wide_options') or []):
        if not isinstance(o,dict) or not o.get('applies_to_units') or not isinstance(o.get('points'),(int,float)): continue
        for u in army['units']:
            if u['id'] in o['applies_to_units'] and not any(x.get('id')==o['id'] for x in u.get('options') or []):
                x={'id':o['id'],'kind':o.get('kind','add'),'points':(o.get('points_by_unit') or {}).get(u['id'],o['points']),'whole_unit':True}
                if o.get('takes'): x['takes']=o['takes']
                u['options']=list(u.get('options') or [])+[x]
    for u in army['units']:
        lv=[v for v in u.get('looted_vehicles') or [] if isinstance(v,dict) and firstnum(v.get('points'))]
        if lv and not any(o.get('id')=='looted' for o in u.get('options') or []):
            u['options']=[{'id':'looted','kind':'vehicle','required':True,'points_basis':'per_model','choices':[{'name':v['name']+(' (weapons extra)' if isinstance(v['points'],str) else ''),'points':firstnum(v['points'])} for v in lv]}]+list(u.get('options') or [])
def write_list(lid):
    army=build_list(lid); os.makedirs(OUT+'lists',exist_ok=True)
    if 'choices' not in army: unit_extras(lid,army); army['choices']=army_choices(lid,army)
    put(f'lists/{lid}',json.dumps({k:v for k,v in army.items() if k not in ('pool','log')},ensure_ascii=False,separators=(',',':'),default=str))
    return army
# ---- what the library holds
reg=L(B+'lists.yaml')['lists']; lib=[]
for lid,meta in reg.items():
    d=B+f'factions/{lid}/'; fa=(L(d+'faction.yaml').get('faction') or {})
    n=sum(len(L(f).get('units') or []) for f in glob.glob(d+'units-*.yaml')+[d+'transports.yaml'] if os.path.exists(f))
    army=write_list(lid); loadable=len(army['units'])>0
    for m in army.get('log') or []: print('  !',lid,m)
    na=sorted({k for u in army['units'] for k in u.get('not_applied') or []})
    if fa.get('parent'): print(f"  {lid}: {len(army['units'])} units ({sum(1 for u in army['units'] if u.get('from_parent'))} from {fa['parent']}, {sum(1 for u in army['units'] if u.get('based_on'))} changed){'; kept as notes: '+', '.join(na) if na else ''}")
    lib.append({'id':lid,'name':fa.get('name',lid),'family':meta['family'],'source':meta['source_label'],'units':n,'in_builder':len(army['units']),'parent':fa.get('parent'),'loadable':loadable})
put('lists','[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in lib)+'\n]')
print(len(recs),'rules;',len(lib),'lists;',sum(1 for l in lib if l['loadable']),'loadable;',sum(os.path.getsize(OUT+'lists/'+f) for f in os.listdir(OUT+'lists'))//1024,'KB of list data')
