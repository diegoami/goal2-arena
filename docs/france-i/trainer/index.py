from audit import *
r=[]
for i,e in rows():
 x=e[-1];s=x['side'];a=x['result'];p=get(e,'plan')
 gf,ga=ordered(a['score'],s)
 sf,sa=ordered(a['board']['statistics']['shots'],s)
 r.append((i,x['competition'],x['opponent'],gf,ga,sf,sa,p['formation'],'Man to man' if p['team']['8'] else 'Zonal',len(get(e,'rotation')['rested'])))
with open('results.csv','w') as f:
 w=csv.writer(f)
 w.writerow('game stage opponent gf ga shots faced shape marking rotated'.split())
 w.writerows(r)
d=['# France I · Euro 2028','', '## Sporting summary','']
table=rd(f'logs/{len(r):02}-table.json')['groups'][0]
print([(x['name'],x['played'],x['points']) for x in table['rows']])
rank,fr=next((j+1,t)for j,t in enumerate(table['rows'])if t['country']==11)
d+= [f"**France are {rank} of {len(table['rows'])} in qualifying group {table['group']}** with {fr['points']} points from {fr['played']} fixtures. Qualification remains open.",'']
for kind in ['qualifying','friendly']:
 games=[x for x in r if x[1]==kind]
 counts=[sum((x[3]>x[4])-(x[3]<x[4])==k for x in games)for k in [1,0,-1]]
 d.append(('Qualifiers' if kind=='qualifying' else 'Friendlies')+' · '+ '–'.join(map(str,counts))+' W–D–L · goals %s–%s · shots %s–%s'%(tuple(sum(x[k] for x in games) for k in range(3,7))))
 d.append('')
d+=['Game | Opponent | Stage | France first | Shots | Formation | Marking | Rotated','---|---|---|---|---|---|---|---']
for i,stage,op,g,a,sh,ag,form,mode,rot in r:d.append(f'[{i:02}]({i:02}.md) | {op} | {stage} | {g}–{a} | {sh}–{ag} | {form} | {mode} | {rot}')
d+=['','Rotated counts changes from the XI the same shape would have produced without the fixture workload rule. Each game links to the XI, bench, opponent settings, seven formation scores, live decisions, screenshots and game log.','','## What changed','','[Austria](01.md) and [Italy](02.md) both saw 5-3-2 win a close selection vote. Italy’s full-pitch pressure and long passing raised the value of the sweeper. Schillaci scored at 53 minutes. Bonnet advanced and Duval came on at centre-forward. Di Chiara doubled Italy’s lead. France finished with one shot on target.','','[Romania](03.md) outshot France 8–1 against a 5-4-1. Against [Denmark](04.md), a single central striker made a three-man defence look reasonable. Kristensen scored a hat-trick. The trainer advanced Durand at 30 minutes and immediately covered André’s injury at 33, but France failed to take a shot.','','After six shots in four games, I increased the reward for a 4-3-3 with two wingers and a centre-forward. That shape pushes up to support the target. All seven options remain available. A new national team and a changing policy make this an exploratory career. The results cannot establish whether five defenders caused Italy’s problems.']
Path('README.md').write_text('\n'.join(d)+'\n')
d[4]=d[4].replace('2 of 4','second')
d+=['','## Two wins with wingers','','The trainer calls the LW–CF–RW template 4-3-3. Goal2 counts both wingers with the midfielders and displays **4-5-1**. The confirmed roles and the [tactics screen](shots/06-shape-47.png) describe the same setup.','','[Finland](05.md) conceded twice inside 18 minutes. France took six shots, as many as in the opening four games combined. Against [Albania](06.md) we kept the wingers, used half pitch against the offside trap and quick, long passes against stand ground. Roussel opened the scoring. Marchand scored three times. Four goals on five shots makes the scoreline a poor guide to our advantage in chances.','','![France after two qualifiers](shots/06-table.png)','','[Results CSV](results.csv) · [Trainer](trainer/) · [Issue #3](https://github.com/diegoami/goal2-arena/issues/3)','','Fresh 2028 France save, intended endpoint 2048 or dismissal. The first four games used c927c6a, then da7a693 for games five and six. No imported scouting history or rerolls. Screens are native game views rendered from recorded match packets, desks and scoreboards. The checkpoint after Albania remains private.']
Path('README.md').write_text('\n'.join(d)+'\n')
