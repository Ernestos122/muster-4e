import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# Finds units that exist in more than one list of the same family, gives each
# version a title with its source, and writes bok/versions.yaml. Safe to re-run.
import yaml, glob, os, re
B=ROOT+'bok/'
reg=yaml.safe_load(open(B+'lists.yaml')); L=reg['lists']
def norm(n): return re.sub(r'[^a-z0-9]+',' ',re.sub(r'^\d+-\d+\s+','',n.lower())).strip()
alias={}
for fam,a,b in reg.get('same_unit') or []: alias[(fam,norm(b))]=norm(a)
groups={}; files={}
for fac,meta in L.items():
    for f in sorted(glob.glob(B+f'factions/{fac}/units-*.yaml'))+[B+f'factions/{fac}/transports.yaml']:
        if not os.path.exists(f): continue
        for u in (yaml.safe_load(open(f)) or {}).get('units',[]):
            if u.get('inherits') and not u.get('changes'): continue   # plain 'see the parent codex' pointer, not a separate version
            k=(meta['family'],norm(u['name'])); k=(k[0],alias.get(k,k[1]))
            groups.setdefault(k,[]).append((fac,u['id'],u['name'],f))
multi={k:v for k,v in groups.items() if len({x[0] for x in v})>1}
titles={}   # (file, unit id) -> title
out={}
for (fam,nm),vs in sorted(multi.items()):
    out.setdefault(fam,[]).append({'unit':vs[0][2],'versions':[{'list':fac,'id':uid,'title':f"{name} ({L[fac]['source_label']})"} for fac,uid,name,f in vs]})
    for fac,uid,name,f in vs: titles[(f,uid)]=f"{name} ({L[fac]['source_label']})"
# write titles into the unit files (insert or replace a `title:` line right after the unit's name line)
changed=0
LABELS=tuple('('+m['source_label']+')' for m in L.values())
unit_indent=None
for f in {k[0] for k in titles}|{f for vs in groups.values() for _,_,_,f in vs}:
    lines=open(f).read().split('\n'); res=[]; cur=None; i=0; dirty=False
    while i<len(lines):
        ln=lines[i]; m=re.match(r'^(\s*)-\s+id:\s*([\w.-]+)\s*$',ln)
        if m and len(m.group(1))==2: cur=m.group(2); unit_indent=4     # units sit at indent 2; nested ids (rules, options) are ignored
        t=re.match(r'^(\s+)title:\s*(.*)$',ln)
        if t and cur is not None and len(t.group(1))==unit_indent:
            if t.group(2).strip('"').endswith(LABELS):
                dirty=True; i+=1; continue        # old generated title; re-added below if still needed
            ln=f"{t.group(1)}epithet: {t.group(2)}"; dirty=True   # a character's printed epithet, never dropped
        fl=re.match(r'^  - \{id: ([\w.-]+), name: ("[^"]*"|[^,{}]+)(, title: "[^"]*")?(.*)$',ln)   # one-line (flow style) unit entry
        if fl:
            cur=None; old_t=fl.group(3) or ''; keep=old_t if old_t and not old_t[9:].strip('"').endswith(LABELS) else ''
            want=f', title: "{titles[(f,fl.group(1))]}"' if (f,fl.group(1)) in titles else keep
            new_ln=f"  - {{id: {fl.group(1)}, name: {fl.group(2)}{want}{fl.group(4)}"
            if new_ln!=ln: ln=new_ln; dirty=True
        res.append(ln)
        n=re.match(r'^(\s+)name:\s',ln)
        if n and cur is not None and len(n.group(1))==4 and (f,cur) in titles and not lines[i-1].strip().startswith('- {'):
            res.append(f'{n.group(1)}title: "{titles[(f,cur)]}"'); dirty=True
        i+=1
    if dirty: open(f,'w').write('\n'.join(res)); changed+=1
yaml.safe_dump({'generated_by':'scripts/versions.py','families':out},open(B+'versions.yaml','w'),sort_keys=False,allow_unicode=True,width=200)
bad=[]
for (f,uid),t in titles.items():
    us={u['id']:u for u in yaml.safe_load(open(f)).get('units',[])}
    if us.get(uid,{}).get('title')!=t: bad.append((f.replace(B,''),uid))
print('titles not written:',bad or 'none')
print(f"{len(multi)} units have more than one version; {len(titles)} titled entries; {changed} files touched")
for fam,rows in out.items(): print(' ',fam+':',', '.join(r['unit'] for r in rows)[:300])
