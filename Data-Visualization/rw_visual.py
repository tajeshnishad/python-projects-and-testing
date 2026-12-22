import matplotlib.pyplot as mpl

from random_walk import RandomWalk
rw = RandomWalk()

rw.fill_walk()

fig, ax = mpl.subplots()
ax.scatter(rw.x_values,rw.y_values,s=5)

# ax.set_aspect("equal")
mpl.savefig("random_walk.png",bbox_inches='tight')
mpl.show()