from workload import weight
friendly={'kind_name':'friendly'}
qual={'kind_name':'qualifying'}
assert weight('friendly',[qual])>weight('friendly',[friendly,qual])>weight('friendly',[friendly,friendly])
assert weight('friendly',[])==13
assert weight('group stage',[qual])<weight('friendly',[qual])
assert weight('qualifying',[friendly])==0
print('Upcoming fixture weights OK')
