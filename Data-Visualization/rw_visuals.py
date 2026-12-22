from random_walk_prac import RandomWalkPractise
import matplotlib.pyplot as mpl

rw = RandomWalkPractise()
rw.take_walk()

mpl.style.use("classic")

fig, ax = mpl.subplots()
number_range = range(rw.total_numbers)

ax.scatter(rw.x_values,rw.y_values,c=number_range,cmap = mpl.cm.Reds,edgecolors='none',s=15)
ax.scatter(0,0,c="green",edgecolors='none',s=100)
ax.scatter(rw.x_values[-1],rw.y_values[-1],c='blue',edgecolors='none',s=100)
ax.set_xlabel("X-Variable")
ax.set_ylabel("Y-Variable")
mpl.savefig("Data-Visualization/plotting_starting_ending_Points.png")

mpl.show()