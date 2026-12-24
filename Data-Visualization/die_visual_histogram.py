import plotly.express as px
from rolling_dice import Die

die = Die()
die_data = []
for roll_die in range(1,1000):
    roll_die = die.roll_die()
    die_data.append(roll_die)

poss_results = range(1,die.num_sides+1)
frequencies = []

for results in poss_results:

    frequency = die_data.count(results)
    frequencies.append(frequency)

title = "Results of rolling one die D6 1,000 times"
labels = {"x": "Results","y": "Frequency of results"}

fig = px.bar(x=poss_results,y=frequencies,title=title,labels=labels)
fig.show()