import os
exec(open('screens.py').read().split('for file in sorted')[0])
from goal2.desktop import native_history,native_tournament
from goal2.ui.native_tournament import NativeTournamentScreen
from goal2.ui.native_squad import NativeSquadScreen
from goal2.ui.native_history import NativeHistoryScreen
from dataclasses import asdict
for file in sorted(Path('logs').glob('*.jsonl')):
 k=file.stem
 if int(k)>int(os.environ.get("THROUGH",999)):continue
 if not Path('states/'+k+'.native').exists():continue
 if Path('logs/'+k+'-competition.json').exists():continue
 rows=[json.loads(l) for l in file.read_text().splitlines()]
 if not rows or rows[-1]['kind'] not in ['result','end']:continue
 path=Path('states/%02d.native'%(int(k)-1))
 c=decode(path.read_bytes())
 model=NativeSaveOwner(c)
 if rows[-1]['kind']=='result':
  window.replace_home(NativeSquadScreen(window,model))
  shot(k+'-pool')
  moved=Path('states/desk'+k+'.native')
  if moved.exists():
   ex=next(x for x in rows if x['kind']=='exchange')
   for path2,tag,w in [(path,'before',ex['off']),(moved,'after',ex['on'])]:
    sc=NativeSquadScreen(window,NativeSaveOwner(decode(path2.read_bytes())))
    window.replace_home(sc)
    sc.show_side('squad')
    sc.move(next((j for j,p in enumerate(sc.rows()) if p['id']==w),0))
    shot(k+'-desk-'+tag)
  before=asdict(model.desk_view(data_path=window.target.goal_dat).fixture) if model.desk_view(data_path=window.target.goal_dat).fixture else None
 else:before=None
 c=decode(Path('states/'+k+'.native').read_bytes())
 view=native_tournament.read(c,data_path=window.target.goal_dat)
 Path('logs/'+k+'-competition.json').write_text(json.dumps(dict(cup=view.competition(view.continent()),finals=[g for g in view.finals()['groups'] or () if g['managed']],bracket=view.bracket(view.continent())),default=str))
 groups=[g for g in view.tournament()['groups'] or () if g['managed']]
 past=native_history.read(c,data_path=window.target.goal_dat)
 if rows[-1]["kind"]=="result":
  window.replace_home(NativeTournamentScreen(window,view,after=[16]))
  shot(k+'-table')
 if rows[-1]['kind']=='end' or k in ['18','36']:
  window.replace_home(NativeHistoryScreen(window,past))
  shot(k+'-history')
 Path('logs/'+k+'-table.json').write_text(json.dumps(dict(before=before,groups=groups,history=past),default=str))
 print(k,before and before['index'],rows[-1].get('result',{}).get('index'))
