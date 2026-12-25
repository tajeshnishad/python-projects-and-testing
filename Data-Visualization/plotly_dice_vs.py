import plotly.express as px

from die_class import Die

die_1 = Die(4)
die_2 = Die(8)

results = []

for result in range(1,1000):
    result = die_1.roll_die() + die_2.roll_die()
    results.append(result)

frequencies = []
max_num = die_1.num_sides + die_2.num_sides
poss_range = range(2,max_num+1)

for result in poss_range:
    frequency = results.count(result)
    frequencies.append(frequency)

fig = px.bar(x=poss_range,y=frequencies,title="Using Matplotlib library",labels={"x":"Value","y":"Frequency of Values"})
fig.show()