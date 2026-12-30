"""Use the same worker but retain only the visible clock from each tick."""

from pathlib import Path
from goal2.game import season_worker
import arena

src = Path(season_worker.__file__).read_text()
begin = src.index(
    "                        from goal2.game.watched_pitch import snapshot,validate"
)
end = src.index("                        continue", begin)
src = (
    src[:begin]
    + """                        frames.append({'minute':event.minute})
                        self.frame_sequence+=1
                        self.frame_watermark=self.event_count
"""
    + src[end:]
)
namespace = {"__name__": "clock_worker"}
exec(compile(src, "clock_worker", "exec"), namespace)
arena.SeasonWorker = namespace["SeasonWorker"]
