"""Use fixture order and recent appearances. Never infer exact recovery days."""
from capture import *
from collections import Counter
def appearances(i):
 counts=Counter()
 for j in range(max(1,i-2),i):
  events=[json.loads(line) for line in Path(f'logs/{j:02}.jsonl').read_text().splitlines()]
  played=set()
  for e in events:
   if e['kind']=='confirmed':played.update(map(int,e['positions']))
   if e.get('minute') and e['kind']=='decision':
    played.update(z for w,z in e['answer'].get('substitutions',[]))
  counts.update(played)
 return counts

def weight(kind,next_games):
 if kind=='friendly':
  return 13 if not next_games or next_games[0]['kind_name']!='friendly' else 7 if len(next_games)>1 and next_games[1]['kind_name']!='friendly' else 3
 if kind=='group stage':return 4
 return 2 if next_games and next_games[0]['kind_name']!='friendly' else 0

def plan_load(i,kind,fixtures,cards,avail,quality,energy):
 load=appearances(i)
 upcoming=fixtures[1:4] if fixtures and fixtures[0]['kind_name']==kind else []
 budget=weight(kind,upcoming)
 protected=set()
 for r in range(14):
  natural=[w for w in avail if cards[w]['club_position']==r]
  protected.update(sorted(natural,key=lambda w:-quality(cards[w],r))[:2 if r==2 else 1])
 cost={w:round(budget*((w in protected)+.35*load[w]+.15*max(0,12-energy(cards[w]))),2) for w in avail}
 log(i,'workload',schedule=fixtures[:4],upcoming=upcoming,weight=budget,recent=load,protected=sorted(protected),cost=cost)
 return cost,protected,budget
