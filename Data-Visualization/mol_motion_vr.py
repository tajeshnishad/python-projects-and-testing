from molecular_motion import MolecularMotion

import matplotlib.pyplot as mpl

rw = MolecularMotion(50_000)
rw.random_motion()

mpl.style.use("classic")

fig, ax = mpl.subplots()
ax.plot(rw.x_values,rw.y_values,color ="red",linewidth = 1)

ax.scatter(0,0,c = 'green',edgecolors='none',s=50)
ax.scatter(rw.x_values[-1],rw.y_values[-1],c='black',edgecolors='none',s=50)
ax.get_xaxis().set_visible(False)
ax.get_yaxis().set_visible(False)

mpl.savefig("Data-Visualization/15-4Modifing_motion[x=1].png")
mpl.show()