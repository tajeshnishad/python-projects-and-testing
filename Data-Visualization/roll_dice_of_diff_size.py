import plotly.express as px
from rolling_dice import Die

die_1 = Die()
die_2 = Die(10)

results = []

for result in range(50_000):
    result = die_1.roll_die() + die_2.roll_die()
    results.append(result)

max_output_number = die_1.num_sides + die_2.num_sides

frequencies = []
poss_results = range(2,max_output_number)

for result in poss_results:
    frequency = results.count(result)
    frequencies.append(frequency)
print(frequencies)

fig = px.bar(x=poss_results,y=frequencies,title="D6 & D10 dies 1000 roll reults",labels={"x":"values","y":"frequency of values"})
fig.update_layout(xaxis_dtick =1)
fig.show()
fig.write_html("Data-Visualization/dicevisuals_d6d10.html")