from pathlib import Path
import json,csv,sys
from collections import Counter
rd=lambda p: json.loads(Path(p).read_text())
def rows():
 for p in sorted(Path('logs').glob('*.jsonl')):
  events=[json.loads(line) for line in p.read_text().splitlines()]
  if events and events[-1]['kind']=='result':
   yield int(p.stem),events
def get(seq,k):return next((r for r in seq if r['kind']==k),{})
def ordered(pair,side):return [pair[side],pair[1-side]]
