from two_die import Die
import plotly.express as px

die_1 = Die(8)
die_2 = Die(8)
results = []
for result in range(1,1001):
    result = die_1.roll_die() + die_2.roll_die()
    results.append(result)

frequencies = []
max_number_on_die = die_1.die_sides + die_2.die_sides
poss_results = range(2,max_number_on_die+1)

for result in poss_results:
    frequency = results.count(result)
    frequencies.append(frequency)

print(frequencies)

fig = px.bar(x=poss_results,y=frequencies,title= "Two D8's rollover",labels= {"x":"Values","y":"Frequency of Values"})
fig.show()