exec(open('screens.py').read().split('for file in sorted')[0])
from goal2.game.stopped_view import StoppedMatchView
from goal2.ui.s19_bench import BenchAnswer,BenchScreen
from goal2.desktop.native_squad_model import NativeSquadModel
from types import SimpleNamespace
import gzip
def show(i,n,focus):
 k=f'{i:02}'
 events=[json.loads(l) for l in Path('logs/'+k+'.jsonl').read_text().splitlines()]
 ref=next(x for x in events if x['kind']=='decision' and x.get('n')==n%10000)
 packet=json.loads(gzip.open(f'private/{k}-{n}.gz','rt').read())
 view=StoppedMatchView.from_packet(packet,request=packet['request'],decision=packet['preview']['decision'],managed_country=11,data=packet['data'])
 source=NativeSquadModel(decode(Path(f'states/{i-1:02}.native').read_bytes()),window.target.goal_dat)
 model=SimpleNamespace(view=lambda:dict(country_name="France"),state=view.display_state(),goaldat=source.goaldat)
 from goal2.data import load
 from dataclasses import replace
 model.goaldat=replace(load(window.target.goal_dat.read_bytes()),player_names=model.goaldat.player_names,player_initials=model.goaldat.player_initials)
 from goal2.ui.s07_team_info import CountryTacticsScreen
 country=next(w for w in view.sides if w!=11)
 window.replace_home(CountryTacticsScreen(window,model,country))
 shot(f"{k}-rival-{n}")
 answer=BenchAnswer.from_stopped_view(model,view,minute=ref['minute'],score=ref['score'])
 team=events[-1]['opponent']
 names=['France',team] if not ref['side'] else [team,'France']
 screen=BenchScreen(window,model,answer,names=names)
 window.replace_home(screen)
 screen.move(answer.words().index(focus))
 shot(f'{k}-bench-{n}-{focus}')
 from goal2.ui.s10_team_tactics import TeamTacticsScreen
 window.replace_home(TeamTacticsScreen(window,model,answer=answer))
 shot(f'{k}-shape-{n}')
 from goal2.ui.s09_player_tactics import PlayerTacticsScreen
 window.replace_home(PlayerTacticsScreen(window,model,focus,bench=answer))
 shot(f'{k}-personal-{n}-{focus}')
for arg in sys.argv[1:]:show(*map(int,arg.split(',')))
