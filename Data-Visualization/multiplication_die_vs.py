from multiplication_die_roll import Die
import plotly.express as mp

die_1 = Die()
die_2 = Die(10)
results = []

for result in range(1,1001):
    result = die_1.roll_die() * die_2.roll_die()
    results.append(result)

frequencies = []
max_result = die_1.die_sides * die_2.die_sides
posss_result = range(1,max_result+1)

for result in posss_result:
    frequency = results.count(result)

    frequencies.append(frequency)

print(frequencies)

fig = mp.scatter(x=posss_result,y=frequencies)
fig.show()
fig = mp.bar(x=posss_result,y=frequencies)
fig.update_layout(xaxis_dtick =1)
fig.show()