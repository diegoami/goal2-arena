from audit import *
import re
previous=None
for i,e in rows():
 k=f'{i:02}';end=e[-1];s=end['side'];r=end['result'];p=get(e,'plan');g=get(e,'confirmed')
 assert (r['first'],r['second'])[s]==11 and r['managed']==11
 if previous:assert previous==e[0]['hash']
 previous=end['hash']
 assert p['formation']==max(p['scores'],key=p['scores'].get)
 assert len(p['scores'])==7
 assert len(g['positions'])==11 and len(set(g['positions']))==11
 assert p['team']['8']==(1 in g['positions'].values())
 if not p['team']['8']:assert not any(g['marks'].values())
 for x in e:
  if x['kind']=='decision' and x['context'] in ('half_time','pause','substitution'):
   assert bool(x['tactics']&128)==p['team']['8']
 shots=list(Path('shots').glob(k+'-*.png'))
 assert all(any(f.name.startswith(k+'-'+t) for f in shots) for t in ['desk','pool','shape','personal','full'])
 print(i,end['opponent'],ordered(r['score'],s),p['formation'],len(shots),'screens')
for f in Path('.').glob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if not link.startswith('https'):assert Path(link).exists(),(f,link)
