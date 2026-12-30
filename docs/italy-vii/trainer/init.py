from arena import *
import os
rust_match.install_desktop(Path(os.environ["KIT"]))
state=native_new_game.new_game(Path(os.environ['DAT']),native_new_game.clock(2028,datetime.fromisoformat('2000-06-15T12:00:00')),16)
from capture import save
assert not Path("states/00.native").exists()
print(save(0,state))
a=Arena(state,16)
cal=a.calendar()[1]
print(cal)
Path("end-season.txt").write_text(str(cal["season"]+10))
a.worker.close()
