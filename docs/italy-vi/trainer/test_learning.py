from learning import attack, overloaded, recall
from matchup import markmap

assert attack(46, -1, 2, 40, False) and attack(45, 0, 0, 0, False)
assert not attack(46, 1, 0, 0, True) and not attack(30, -1, 0, 0, True)
assert not overloaded({(2, 31): 2}) and overloaded({(2, 31): 1, (2, 32): 1}) == {2}
g = dict(
    eleven=[dict(id=2, name="A")], opponent=[dict(id=31, name="B")], bench=[], pool=[]
)
p = dict(report=5, country=1, pairs=[[2, "A", 31, "B"]])
assert recall([p, p], {"country": 1}, g)[1][2, 31] == 12
assert not recall([p], {"country": 3}, g)[1]
g["opponent"][0]["name"] = "other"
assert not recall([p], {"country": 1}, g)[1]
u = {k: dict(skills=dict(marking=18, tackling=18)) for k in (2, 3)}
them = {31: dict(position=13, skills=dict(shooting=18, crossing=10, passing=10))}


def choose(**kw):
    return markmap({2: 2, 3: 2}, them, u, lambda w: 14, {2: 31}, **kw)[0]


assert choose() == {2: 31} and choose(memory={(2, 31): 6}) == {3: 31}
assert choose(pressure={(2, 32): 1, (2, 33): 1}) == {3: 31}
print("Decision checks passed")
