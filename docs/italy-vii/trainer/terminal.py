"""Validate the isolated recovery against all original evidence before appending the missing result."""
from policy import *
from goal2.core import views
from goal2.desktop import native_tournament
def read(file):
 rows=list(map(json.loads,Path(file).read_text().splitlines()))
 for x in rows:
  x.pop('n',None)
  x.get('response',{}).pop('request',None)
 return rows
a,b=map(read,['logs/92.jsonl','recovery/logs/92.jsonl'])
assert len(a)==113 and a==b
state=json.loads(Path('recovery/private/post.json').read_text())
im=Image.from_state(state,engine_tables.load())
d=views.desk(im)
assert d['sacked'] and not im.managed_countries()
r=json.loads(Path('recovery/private/score.json').read_text())
assert a[-1]['score']==r['score']==[1,0] and a[-1]['context']=='post_match'
groups=native_tournament._groups(views.tournament(im,country=16,world=False,display='qualifying'),1,16)
group=[g for g in groups if g['managed']]
print([(x['name'],x['played'],x['points']) for g in group for x in g['rows']])
terminal=dict(year=d['year'],stage=d['stage'],sacked=d['sacked'],rating=d['rating'],team=d['team'],active=im.managed_countries(),matched=len(a),decisions=sum(x['kind']=='decision' for x in a),ignored=['decision sequence number','worker request number'],hash=canonical_hash(state))
print(terminal)
Path('logs/92-terminal.json').write_text(json.dumps(terminal,indent=2))
Path('logs/92-table.json').write_text(json.dumps(dict(groups=group)))
Path('logs/92-competition.json').write_text(json.dumps(dict(finals=[],cup={'year':2036,'name':'European Championship'})))
log(92,'result',side=1,opponent='Greece',competition='qualifying',result=r,hash=terminal['hash'],status='complete',terminal=terminal)
