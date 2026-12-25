import matplotlib.pyplot as mpl
from practise_rw import RandomWalk

rw = RandomWalk()
rw.rand_walk()

fig, ax  = mpl.subplots()
ax.scatter(x= rw.x_value,y=rw.y_value,color = "red",s=2)

mpl.show()