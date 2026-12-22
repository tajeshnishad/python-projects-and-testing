import matplotlib.pyplot as mpl

from Windy_drone import DroneDrift

rw = DroneDrift()

rw.stimulate_drift()
# mpl.style.use("Solarize Light2")

fig, ax = mpl.subplots()
ax.scatter(rw.x_values,rw.y_values,c=rw.y_values,cmap = mpl.cm.Reds,s=10)

mpl.show()