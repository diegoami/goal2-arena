"""Reconcile the match record and document the effect of selection decisions."""
from audit import *
from collections import defaultdict
data=list(rows())
byyear=defaultdict(list)
records=[];rotations=[];stats=[];previous=None
def players(e):
 g=get(e,'cards')
 return {p['id']:p for k in ('eleven','bench','pool') for p in g[k]}
def csvfile(name,items):
 with open(name,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(items[0]));w.writeheader();w.writerows(items)
def line(a):
 return '–'.join(map(str,a))
for i,e in data:
 k=f'{i:02}';end=e[-1];s=end['side'];r=end['result'];p=get(e,'plan');g=get(e,'confirmed')
 assert i==len(records)+1 and (previous is None or previous==get(e,'start')['hash'])
 previous=end['hash']
 year=get(e,'permission')['calendar']['year']
 names=rd('logs/'+k+'-names.json')
 gf,ga=ordered(r['score'],s);sf,sa=ordered(r['board']['statistics']['shots'],s)
 shoot=r.get('shootout')
 outcome=('W' if r['winner']==s else 'L') if shoot else ('W' if gf>ga else 'D' if gf==ga else 'L')
 kind=end['competition']
 phase=kind if kind in ('friendly','qualifying') else 'finals'
 xi={int(w):z for w,z in g['positions'].items()};cards=players(e)
 assert len(xi)==11 and all(cards[w]['eligible'] for w in xi)
 en=lambda w:cards[w]['characteristics'][2][2]
 planned=get(e,'rotation').get('rested',[])
 used={t[1] for x in e if x.get('minute') and x['kind']=='decision' for t in x['answer'].get('substitutions',[])}
 follow=data[i][1] if i<len(data) else []
 after=players(follow) if follow else {}
 for w in planned:
  same=w in after and after[w]['name']==cards[w]['name']
  rotations.append(dict(game=i,year=year,kind=kind,player=names.get(str(w),w),word=w,energy=en(w),came_on=w in used,next_game=i+1 if follow else '',next_energy=after[w]['characteristics'][2][2] if same else '',next_start=str(w) in get(follow,'confirmed')['positions'] if same else ''))
 stops=[x for x in e if x['kind']=='decision' and x['context'] in ('pause','half_time','substitution','extra_time')]
 checks=[x for x in e if x['kind']=='mark_check']
 discrepancies=sum((x['actual'][w] or 0)!=z for x in checks for w,z in x['requested'].items())
 sub=sum(x['team']==s for x in r['substitutions'])
 shots=list(Path('shots').glob(k+'-*.png'))
 assert all(any(f.name.startswith(k+'-'+t) for f in shots) for t in ['desk','pool','shape','personal','full']),k
 row=dict(game=i,year=year,fixture=r['index'],kind=kind,phase=phase,opponent=end['opponent'],outcome=outcome,gf=gf,ga=ga,shootout=line(ordered(shoot['score'],s)) if shoot else '',shots=sf,faced=sa,formation=p['formation'],gaps=len(p['gaps']),subs=sub,rotation=len(planned),average=round(sum(en(w) for w in xi)/11,1),minimum=min(map(en,xi)),stops=len(stops),mismatches=discrepancies,screens=len(shots),hash=end['hash'])
 records.append(row);byyear[year].append(row)
csvfile('results.csv',records);csvfile('rotation.csv',rotations)
def record(rs):
 return line(sum(t['outcome']==z for t in rs) for z in 'WDL')+' · '+line(sum(t[z] for t in rs) for z in ('gf','ga'))+' · '+line(sum(t[z] for t in rs) for z in ('shots','faced')) if rs else '—'
def phases(rs):
 return [record([r for r in rs if r['phase']==p]) for p in ('qualifying','finals','friendly')]
def leader(rows):
 return next((f"{n+1} of {len(rows)}, {t['points']} pts" for n,t in enumerate(rows) if t['country']==16),'—')
def result(r):return r['opponent']+' '+line([r['gf'],r['ga']])+(' (pens '+r['shootout']+')' if r['shootout'] else '')
ended=Path(f"logs/{len(records)+1:02}.jsonl")
final={}
if ended.exists():
 last=json.loads(ended.read_text().splitlines()[-1])
 if last['kind']=='end':final=last['calendar']
top=['# Italy VII · The 20-year career','## Sporting summary','Year | Tournament | Qualifying position | Outcome | Last competitive result','---|---|---|---|---']
totals=['Competition | Qualifying | Finals | Friendlies','---|---|---|---']
for year,rs in byyear.items():
 cup='European Championship' if year%4==0 else 'World Cup'
 qual=[r for r in rs if r['phase']=='qualifying'];fin=[r for r in rs if r['phase']=='finals']
 done=year<max(byyear) or bool(final) or year<=int(os.getenv('CLOSED',0))
 pos='—';fg='';lastgame=result((fin or qual)[-1]) if fin or qual else '—'
 if qual:
  groups=rd(f"logs/{rs[-1]['game']:02}-table.json")['groups']
  if groups:pos=leader(groups[0]['rows'])
 if fin:
  groups=rd(f"logs/{rs[-1]['game']:02}-competition.json")['finals']
  if groups:fg=leader(groups[0]['rows'])
  stage=fin[-1]['kind'].replace('qtr-final','quarter-final').replace('last 16','round of 16')
  outcome='Group stage · '+fg if stage=='group stage' else ('Eliminated in '+stage if fin[-1]['outcome']=='L' else 'Won '+stage)
 else:outcome='Did not qualify' if done else 'In progress'
 if data[-1][1][-1].get("terminal") and year==max(byyear):outcome="Dismissed after five qualifiers"
 top.append(f"[{year}](cup-{year}.md) | {cup} | {pos} | {outcome} | {lastgame}")
 totals.append(f'{year} | '+' | '.join(phases(rs)))
 lines=[f'# Italy · {year} {cup}',f'**{outcome}.** Qualifying position {pos}. Last competitive match · {lastgame}.','W–D–L · goals for–against · shots for–against','Qualifying | Finals | Friendlies','---|---|---',' | '.join(phases(rs)),'','Game | Match | Stage | Shots | Shape | Rotated | Subs','---|---|---|---|---|---|---']
 for t in rs:
  k=f"{t['game']:02}"
  lines.append(f"[{k}]({k}.md) | {result(t)} | {t['kind']} | {t['shots']}–{t['faced']} | {t['formation']} | {t['rotation']} | {t['subs']}")
 lines+=['',rd('notes.json').get(str(year),'')]
 Path(f'cup-{year}.md').write_text('\n\n'.join(lines[:3])+'\n\n'+'\n'.join(lines[3:])+'\n')
totals.append('All cycles | '+' | '.join(phases(records)))
report=[top[0],top[1],'\n'.join(top[2:]),'Each cycle links to the full fixture list. Each fixture includes the desk, line-up, bench, custom marking, decisions, screenshots and raw log. Italy’s score comes first.','**W–D–L · goals · shots** by competition. Shootouts count toward the result only.','\n'.join(totals),'[Fixture data](results.csv) · [Rotation follow-up](rotation.csv) · [Trainer](trainer/) · [Opening review](opening.md) · [Issue #2](https://github.com/diegoami/goal2-arena/issues/2)']
rest=[t for t in rotations if not t['came_on'] and t['next_energy']!='']
report+=['## Energy across fixtures','From game 4 the trainer compares the selected XI with the same shape selected for this match alone. It uses the visible fixture order, appearances over the last two games, current energy and the strongest natural players at each post. Exact recovery times are unknown. A friendly directly before competition allows up to 13 points of selection cost, falling to 7 with an intervening friendly and 3 with two more friendlies. The last visible friendly gets the same protection as a pre-qualifier. Group games allow 4 points. Other competitive games allow at most 2. A replacement must have at least 10 energy. Any extra friendly appearance is recorded separately.',f"{len(rotations)} starting places changed. Of {len(rest)} occasions with no later appearance in that game and a matching card at the next fixture, {sum(t['next_energy']>=12 for t in rest)} returned at 12/14 or better and {sum(t['next_start'] for t in rest)} started. These are repeated player observations, not an estimate of energy saved.",'## Audit',f"{len(records)} consecutive matches, {sum(t['screens'] for t in records)} desktop screenshots and {sum(t['stops'] for t in records)} live decisions, including multiple edits at one stoppage. {sum(t['mismatches'] for t in records)} marking requests differed at the following readback. See the JSONL records for retries. Screens were rendered from saved desks, live decision packets and final boards. The saves and game data stay private."]
if final:report.append(f"Career boundary · {final}")
if data[-1][1][-1].get('terminal'):
 report[0]='# Italy VII · 2028–2036'
 report.insert(2,"**Italy dismissed the manager after a 0–1 loss to Greece in 2036.** The planned 20-year career ended after 92 matches, with 39 wins, 24 draws and 29 defeats. The best run was the 2034 World Cup quarter-final. Italy were second with a qualifier still to play when the job ended.")
 report+=["## What the choices tell us","The trainer started 60 games in 5-3-2 and 32 in 5-4-1. All 92 confirmed lineups had a free sweeper. Both shapes could produce chances, but the finals totals were 25 shots for Italy to 50 against. Even at full energy the side struggled to generate shots. A useful next test would compare releasing one flank earlier against keeping both full-backs deep, tracking shots and counters conceded. The formations faced different opponents and this single run cannot isolate their effects.","[Spain](91.md) and [Greece](92.md) illustrate why results alone can mislead. One shot beat Spain. Five shots did not beat Greece. The final game started at 13.7/14 average energy. At 62 minutes Santoro advanced, then Farina replaced Grassi up front. Greece held on.","## How the career ended","The game marked the manager as dismissed, leaving no active managed country. The native save writer requires exactly one, so it rejected the terminal state after full time. The last playable save is after match 91. A single isolated recovery replay from that checkpoint matched all 113 logged entries through the final review, including 22 decisions, after excluding only worker request and decision sequence numbers. The recovered result and terminal state are labelled in the [log](logs/92.jsonl). No new career was joined to this one.","The [terminal record](logs/92-terminal.json) and [table](logs/92-table.json) come from that recovery. The screenshot below uses the game’s native desk with a [read-only adapter](trainer/terminal_screen.py) because an ended career cannot be reopened as a normal save. No state was changed to restore the job.","![Dismissal at the Italy desk](shots/92-dismissal.png)"]
Path('summary.md').write_text('\n\n'.join(report)+'\n')
print('\n'.join(top))
