from rafactoring import RefoctringRW

import matplotlib.pyplot as mpl

rw = RefoctringRW(10_000)
rw.fill_walk()
walk = range(rw.num_points)
mpl.style.use("classic")

fig, ax = mpl.subplots()

ax.scatter(rw.x_points,rw.y_points,c=walk,cmap=mpl.cm.Reds,edgecolors='none',s=5)
ax.set_title("Refactoring",fontsize = 20)
ax.get_xaxis().set_visible(False)
ax.get_yaxis().set_visible(False)

mpl.savefig("Data-Visualization/refactoring15_5.png")
mpl.show()