from audit import *
import re
for p in Path('.').glob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not link.startswith('https'):assert Path(link).exists(),(p,link)
for i,e in rows():
 for t in (f'{i:02}.md',f'logs/{i:02}-table.json',f'logs/{i:02}-competition.json'):assert Path(t).exists(),t
 assert e[-1]['status']=='complete'
 assert get(e,'plan')['team']['8']
 assert get(e,'confirmed')['marks'][next(w for w,r in get(e,'confirmed')['positions'].items() if r==1)] in (None,0)
print('Verified links and fixture records')
