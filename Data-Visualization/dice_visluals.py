import plotly.express as px
from rolling_dice import Die

die_1 = Die()
die_2 = Die()

results = []
for roll_num in range(1000):
    result = die_1.roll_die()+die_2.roll_die()
    results.append(result)

frequencies = []
max_results = die_1.num_sides + die_2.num_sides
poss_results = range(2,max_results+1)

for result in poss_results:

    frequency = results.count(result)
    frequencies.append(frequency)

# print(frequencies)

fig = px.bar(x=poss_results,y=frequencies,title="Results of rolling 2 die D6,D6",labels={"x":"Results","y":"Frequency of results"})

fig.update_layout(xaxis_dtick = 1)

fig.show()