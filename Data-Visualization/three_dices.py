from three_dice import Die

import plotly.express as px

die_1 = Die()
die_2 = Die()
die_3 = Die()
results = []

for result in range(1,1001):
    result = die_1.roll_dice() + die_2.roll_dice() + die_3.roll_dice()
    results.append(result)

frequencies = []
max_number_die = die_3.die_sides + die_2.die_sides + die_1.die_sides
poss_results = range(3,max_number_die+1)

for result in poss_results:
    frequency = results.count(result)
    frequencies.append(frequency)

print(frequencies)
fig = px.bar(x=poss_results,y=frequencies,title="Three dice rollover for 1000 times",labels={"x":"Values","y":"Frequency of Values"})
fig.update_layout(xaxis_dtick=1)
fig.show()