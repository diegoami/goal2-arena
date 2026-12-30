"""Start the Italy trainer from an authorised native Italy desk save."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
from goal2.ui.saves import load
from goal2.game.native_season_save import encode
from arena import Arena


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--save",
        required=True,
        type=Path,
        help="Italy .native.g2game at the opening World Cup qualifying desk",
    )
    parser.add_argument("--goal-dat", required=True, type=Path)
    parser.add_argument("--library", required=True, type=Path)
    parser.add_argument(
        "--out", required=True, type=Path, help="Fresh private output folder"
    )
    parser.add_argument(
        "--prepare-only",
        action="store_true",
        help="Check the inputs and write the opening checkpoint, then exit",
    )
    args = parser.parse_args()
    if not args.library.is_file():
        parser.error("Desktop kit library not found")
    c = load(args.save, args.goal_dat, native=True).campaign
    a = Arena(c.state, 16)
    try:
        _, cal = a.calendar()
        if cal["stage"] != 5 or cal["sacked"]:
            parser.error(
                "Expected an Italy World Cup qualifying desk with a current manager"
            )
    finally:
        a.worker.close()
    dest = args.out.resolve()
    dest.mkdir(mode=0o700, parents=True, exist_ok=False)
    for d in ["states", "private", "logs"]:
        (dest / d).mkdir(mode=0o700)
    (dest / "states/00.native").write_bytes(encode(c))
    (dest / "end-season.txt").write_text(str(cal["season"] + 1))
    # Import the walkthrough's notes only when resuming its exact campaign.
    source = Path(__file__).resolve().parent.parent / "memory.json"
    if (
        c.canonical_hash
        == "4aca4eb921e280c819bd2aa9be65b2caf0467391bf9fe5c52327f6a11f3087ea"
    ):
        (dest / "memory.json").write_bytes(source.read_bytes())
    print("Opening desk", cal, flush=True)
    if not args.prepare_only:
        subprocess.run(
            [sys.executable, "-u", str(Path(__file__).with_name("cycle.py").resolve())],
            cwd=dest,
            env=dict(os.environ, KIT=str(args.library.resolve())),
            check=True,
        )


if __name__ == "__main__":
    main()
