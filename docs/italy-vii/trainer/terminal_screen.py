"""Read-only UI adapter for a dismissed manager with no remaining playable save."""
exec(open('screens.py').read().split('for file in sorted')[0])
from goal2.desktop.native_desk_view import NativeDeskView,DeskManager,DeskCountry,DeskPlayer
from goal2.desktop.native_squad_model import NativeSquadModel
from goal2.ui.native_squad import NativeSquadScreen
from goal2.desktop import native_tournament
from goal2.ui.native_tournament import NativeTournamentScreen
from goal2.core import views
from goal2.game.season import canonical_hash
from dataclasses import replace
state=json.loads(Path('recovery/private/post.json').read_text())
image=Image.from_state(state,engine_tables.load())
from goal2.desktop.core_names import resolver_for
with views.display_player_names(resolver_for(image,window.target.goal_dat)):
 v=views.desk(image)
assert v['sacked'] and not image.managed_countries()
prior=decode(Path('states/91.native').read_bytes())
window.replace_home(NativeSquadScreen(window,NativeSaveOwner(prior)))
shot('92-pool')
t=native_tournament.read(prior,data_path=window.target.goal_dat)
groups=tuple(native_tournament._groups(views.tournament(image,country=16,world=False,display='qualifying'),1,16))
window.replace_home(NativeTournamentScreen(window,replace(t,_groups=groups),after=[16]))
shot('92-table')
class Terminal(NativeSaveOwner):
 def desk_view(self,*,data_path=None):
  return NativeDeskView(state_hash=canonical_hash(state),revision=0,status='complete',manager=DeskManager(v['manager_number'],v['manager'],16),rating=v['rating'],team=DeskCountry(**v['team']),managers=tuple(DeskManager(**row) for row in v['managers']),year=v['year'],stage=v['stage'],stage_word=v['stage_word'],fixture=None,squad=tuple(DeskPlayer(**row) for row in v['squad']),extras=(),sacked=v['sacked'])
window.open_career(Terminal(prior))
shot('92-dismissal')
