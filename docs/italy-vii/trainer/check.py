from audit import *
previous=None
for i,e in rows():
 if previous:assert get(e,'start')['hash']==previous
 previous=e[-1]['hash']
 pending=set();stops=0
 for x in e:
  if x['kind']=='mark_check':
   for w,z in x['requested'].items():
    if (x['actual'][w] or 0)!=z:pending.add((w,z))
    else:pending.discard((w,z))
  if x.get('context') not in ('pause','substitution','half_time','extra_time') or x['kind']!='decision':continue
  posts=dict(x['positions'])
  assert sorted(posts[w] for w in x['eleven'] if w and 1<=posts[w]<=4)==[1,2,2,3,4],x['n']
  assert x['tactics']&128
  stops+=1
 print(i,stops,'stopped decisions, unmatched retries',pending)
