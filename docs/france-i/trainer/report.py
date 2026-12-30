from audit import *
roles='GK SW CB LB RB DM CM LM RM AM LW RW CF ST'.split()
previous=None
for i,e in rows():
 k=f'{i:02}';end=e[-1];p=get(e,'plan');c=get(e,'confirmed');s=end['side'];r=end['result'];g=get(e,'cards')
 if previous:assert get(e,'start')['hash']==previous
 previous=end['hash']
 names=rd('logs/'+k+'-names.json')
 def name(w):return names.get(str(w),str(w)) if w else '—'
 def score(pair):return '–'.join(map(str,ordered(pair,s)))
 cards={str(x['id']):x for group in ('eleven','bench','pool','opponent','opponent_bench') for x in g[group]}
 def energy(w):return cards[str(w)]['characteristics'][2][2]
 stats=r['board']['statistics']
 title=f"France {score(r['score'])} {end['opponent']}"
 print(k,title,score(stats['shots']),p['formation'],p['gaps'])
 md=[f"# {k} · {title}",f"**{end['competition'].capitalize()} · {p['formation']}** · Half-time {score(r['half_time_score'])} · Shots {score(stats['shots'])} · On target {score(stats['on_target'])}",f"[Complete decision log](logs/{k}.jsonl) · [Player names by ID](logs/{k}-names.json) · [Competition record](logs/{k}-table.json)",'## At the desk']
 ex=[x for x in e if x['kind']=='exchange' and not x['refusal']]
 md.append(f"{sum(x['eligible'] for group in ('eleven','bench','pool') for x in g[group])} eligible players at preview. {len(ex)} desk exchanges before final selection. The desk rewarded fit positional cover and upgrades. Preview could change the squad again when permitted.")
 load=get(e,'workload');rot=get(e,'rotation')
 if load:
  def describe(w):
   return f"{name(w)} ({energy(w)}/14, {load['recent'].get(str(w),0)} of last two)"
  upcoming=[(f['first_name'] if f['second']==11 else f['second_name'])+' ('+f['kind_name']+')' for f in load['upcoming']]
  md.append("**Energy planning.** "+("Next in order — "+", ".join(upcoming) if upcoming else "No further confirmed fixture used")+". Rotation weight "+str(load['weight'])+".")
  md.append("Held out of the immediate-form XI — "+(', '.join(map(describe,rot['rested'])) or 'none')+".")
  md.append("Started instead — "+(', '.join(map(describe,rot['started'])) or 'unchanged')+".")
 if p['formation']=='4-3-3':md.append('The trainer labels LW–CF–RW as 4-3-3. The desktop counts the wingers in midfield and displays 4-5-1.')
 md.append('**Opponent orders** · '+', '.join(p['scout']['rows'].values()))
 md.append('**France** · '+', '.join(label[int(p['team'][str(j)])] for j,label in enumerate([('stay back','push forward'),('keep ball','quick pass'),('short','long'),('avoid injury','hard tackling'),('half pitch','full pitch'),('sag back','stand ground'),('play safe','offside trap'),('zonal','man to man')],1)))
 md.append('**Formation comparison** · '+ ' · '.join(f'{shape} ({rating:.1f})' for shape,rating in sorted(p['scores'].items(),key=lambda x:-x[1]))+'. Higher scores reflect the trainer’s preferences, not predicted win probabilities.')
 md.append(p['reason'].replace('..','.'))
 md+=['## Confirmed assignments','Post | France | Natural role | Energy /14 | Marks\n---|---|---|---:|---']
 assert p['team']['8']==(1 in c['positions'].values())
 for w,t in sorted(c['positions'].items(),key=lambda z:z[1]):
  if t in (0,1,12,13):assert not c['marks'][w]
  md[-1]+=f"\n{roles[t]} | {name(w)} | {roles[cards[w]['club_position']]} | {energy(w)} | {name(c['marks'][w])}"
 kick=next(x for x in e if x.get('context')=='pre_match' and 'captain' in x['answer'])
 md+=['Bench — '+', '.join(f'{name(w)} ({roles[cards[str(w)]["club_position"]]}, {energy(w)})' for w in kick['bench'] if w),'Zonal coverage. No individual assignments.' if not p['team']['8'] else 'Uncovered targets after prioritizing threats and role fit — '+(', '.join(name(w) for w in p['gaps']) or 'none'),'## Match decisions','Minute | France first | Decision and reason\n---|---|---']
 for x in e:
  if x['kind']=='alert':
   d=x['details']
   md[-1]+=f"\n{x['minute']} | · | **{x['event'].replace('_',' ').title()}** · {name(d.get('player'))} ({'France' if d['team']==s else end['opponent']})"
  if x['kind']!='decision'  or x['context'] in ('pre_match','set_piece','post_match','substitution_opportunity'):continue
  a=x['answer'];desc=[]
  for w,z in a.get('substitutions',[]):desc.append(name(w)+' → '+name(z))
  for w,z in a.get('marking',{}).items():desc.append(name(w)+' marks '+name(z))
  for w,z in a.get('positions',{}).items():desc.append(name(w)+' → '+roles[z])
  for t,b in a.get('tactics',{}).items():desc.append(('push forward','quick pass','long passes','hard tackling','full pitch','stand ground','offside trap','man marking')[int(t)-1]+(' on' if b else ' off'))
  if a.get('request_substitution'):desc.append('Request bench')
  if a.get('own_tactics'):desc.append('Personal orders for '+', '.join(map(name,a['own_tactics'])))
  md[-1]+=f"\n{x['minute']} | {score(x['score'])} | {', '.join(desc)} {x['why'].replace(' and keep the sweeper free','' if not p['team']['8'] else ' and keep the sweeper free')}"
 md+=['## Game screens','Desktop views rendered from the saved desk, stopped match packets and recorded scoreboard. Live screens show the state at the prompt, before the requested edit.']
 for f in sorted(Path('shots').glob(k+'-*.png')):
  md.append(f'![{f.stem}]({f})')
 Path(k+'.md').write_text('\n\n'.join(md)+'\n')
