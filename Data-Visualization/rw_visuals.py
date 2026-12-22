from random_walk_prac import RandomWalkPractise
import matplotlib.pyplot as mpl

rw = RandomWalkPractise(50_000)
rw.take_walk()

mpl.style.use("classic")

fig, ax = mpl.subplots()
number_range = range(rw.total_numbers)

ax.scatter(rw.x_values,rw.y_values,c=number_range,cmap = mpl.cm.Reds,edgecolors='none',s=1)
ax.scatter(0,0,c="green",edgecolors='none',s=100)
ax.scatter(rw.x_values[-1],rw.y_values[-1],c='blue',edgecolors='none',s=100)

ax.get_xaxis().set_visible(False)
ax.get_yaxis().set_visible(False)

mpl.savefig("Data-Visualization/adding_plot_points.png")
mpl.show()