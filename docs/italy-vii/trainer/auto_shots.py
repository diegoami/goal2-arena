exec(open('bench.py').read().split('for arg in sys.argv')[0])
from audit import rows,get
for i,e in rows():
 ds={x['n']:x for x in e if x['kind']=='decision'}
 opts=[ds[t['n']] for t in e if t['kind']=='board']
 def priority(d):
  a=d['answer']
  return 12*("marking" in a)+10*('own_tactics' in a)+8*('positions' in a)+7*('zone' in d['why'])+5*('Injury True' in d['why'])+3*('substitutions' in a)+2*(d['context']=='half_time')+1*('tactics' in a)
 d=max(opts,key=priority);a=d['answer'];n=d['n']
 w=next(iter(a.get("marking",{}) or a.get('own_tactics',{}) or a.get('positions',{})),None)
 focus=int(w) if w else a.get('substitutions',[[get(e,'confirmed')['captain']]])[0][0]
 if focus not in d['eleven']:focus=next(t for t in d['eleven'] if t)
 if not Path(f'shots/{i:02}-personal-{n}-{focus}.png').exists():
  print(i,n,focus,flush=True);show(i,n,focus)
