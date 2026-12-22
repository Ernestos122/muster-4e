import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# usage: plan_set.py <unit-id> <status> ["next step text"]   then run plan_status.py
import sys,re,datetime
p=ROOT+'bok/plan.yaml'; s=open(p).read(); uid,st=sys.argv[1],sys.argv[2]
pat=re.compile(r'(\{id: '+re.escape(uid)+r', .*?status: )\w+')
assert pat.search(s), 'unit not found'
s=pat.sub(lambda m:m.group(1)+st,s,count=1)
if len(sys.argv)>3:
    s=re.sub(r'(\{id: '+re.escape(uid)+r', [^\n]*?)(, next: "[^"]*")?\}\n', lambda m:m.group(1)+f', next: "{sys.argv[3]}"'+'}\n', s, count=1)
open(p,'w').write(s); print(uid,'->',st)
