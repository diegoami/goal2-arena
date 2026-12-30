import os
from PySide6.QtWidgets import QApplication
from goal2.ui import theme,kits
from goal2.ui.window import Window
from goal2.ui.s20_board import BoardScreen
from goal2.desktop import data_setup
from goal2.desktop.native_save_owner import NativeSaveOwner
from goal2.game.native_season_save import decode
from goal2.game.match_board import board
from goal2.engine.original_match.image import Image
from goal2.game import engine_tables
from goal2.core.views import Memory
from pathlib import Path
import json,sys
app=QApplication([])
theme.install(app)
window=Window(data_setup.paths(Path('../profile').resolve()))
window.resize(*theme.PICTURE)
window.show()
def shot(name):
 for _ in range(3):app.processEvents()
 assert window.grab().save('shots/'+name+'.png')
def desk(path,name):
 c=decode(path.read_bytes())
 window.open_career(NativeSaveOwner(c))
 shot(name)
 return c
for file in sorted(Path('logs').glob('*.jsonl')):
 k=file.stem
 if int(k)>int(os.environ.get("THROUGH",999)):continue
 if (not Path('states/'+k+'.native').exists() and not Path('logs/'+k+'-terminal.json').exists()) or Path('logs/'+k+'-names.json').exists():continue
 rows=[json.loads(l) for l in file.read_text().splitlines()]
 if not rows or rows[-1]['kind'] not in ['result','end']:continue
 path=Path('states/%02d.native'%(int(k)-1))
 c=desk(path,k+'-desk')
 if rows[-1]['kind']=='end':
  desk(Path('states/'+k+'.native'),'final');break
 r=rows[-1]['result']
 image=Image.from_state(c.state,engine_tables.load())
 ids=r['first'],r['second']
 names=[Memory(image).country_name(w) for w in ids]
 colours=kits.compute(lambda off:image.rd(off,1),*ids)
 events=[dict(kind='goal',data=g,minute=g['minute'],score=r['score']) for g in r['goals']]
 events+=[dict(kind='half_time',data={},minute=45,score=r['half_time_score']),dict(kind='full_time',data=r['board'],minute=90,score=r['score'])]
 data=board(events,'full',False,final_board=r['board'])
 from goal2.desktop.core_names import resolver_for
 mem=Memory(image)
 resolve=resolver_for(image,window.target.goal_dat)
 name=lambda w:resolve(w,mem.raw_player_name(w)) if w else ''
 groups=next(x for x in rows if x['kind']=='cards')
 mapping={p['id']:name(p['id']) for g in ('eleven','bench','pool','opponent','opponent_bench') for p in groups[g]}
 data.update(motm_name=name(r['man_of_the_match']),scorer_names=[[name(g['player']) for g in r['goals'] if g['team']==t] for t in (0,1)],recent=[],left=0)
 window.replace_home(BoardScreen(window,None,names,rows[-1]['competition'].upper(),'full',data,lambda:None,colours))
 shot(k+'-full')
 half=next((x for x in rows if x.get('context')=='half_time'),None)
 if half:
  stopped=next(x['board'] for x in rows if x['kind']=='board' and x['n']==half['n'])
  goals=[x['details']|dict(minute=x['minute']) for x in rows[:rows.index(half)] if x['kind']=='alert' and x['event']=='goal' and x['details']['player']]
  halftime=board([dict(kind='goal',data=g,minute=g['minute'],score=half['score']) for g in goals]+[dict(kind='half_time',data={},minute=half['minute'],score=half['score'])],'half',False,stop_board=stopped)
  halftime.update(motm_name='',scorer_names=[[name(g['player']) for g in goals if g['team']==t] for t in (0,1)],recent=[],left=45)
  window.replace_home(BoardScreen(window,None,names,rows[-1]['competition'].upper(),'half',halftime,lambda:None,colours))
  shot(k+'-half')
 Path('logs/'+k+'-names.json').write_text(json.dumps(mapping))
 print(k,names,r['score'])
