from die_class import Die
import matplotlib.pyplot as mpl

die_1 = Die()
die_2 = Die()
results = []

for result in range(1,1001):
    result = die_1.roll_die() + die_2.roll_die()
    results.append(result)

frequencies = []
max_result = die_1.num_sides + die_2.num_sides
poss_results = range(2,max_result+1)


for result in poss_results:
    frequency = results.count(result)
    frequencies.append(frequency)

fig, ax = mpl.subplots()
ax.scatter(x=poss_results,y=frequencies,c=poss_results,cmap=mpl.cm.Reds,edgecolors='none',s=20)
ax.plot(poss_results,frequencies)
ax.set_title("Using Matplotlib library")
ax.set_xlabel("Value",fontsize=12)
ax.set_ylabel("Frequency of values",fontsize=12)

mpl.show()