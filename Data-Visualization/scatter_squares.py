import matplotlib.pyplot as mpl

mpl.style.use("Solarize_Light2")

fig, ax = mpl.subplots()
ax.scatter(2,4)
ax.set_title("Plotting a point",fontsize = 20)
ax.set_xlabel("X-Variable",fontsize = 12)
ax.set_ylabel("Y-Variable",fontsize = 12)

mpl.show()

print("\n")

import matplotlib.pyplot as mpl

mpl.style.use("Solarize_Light2")

fig, ae = mpl.subplots()
ae.scatter(2,4,s= 50)
ae.set_title("Plotting a point",fontsize = 20)
ae.set_xlabel("X-Variable",fontsize = 12)
ae.set_ylabel("Y-Variable",fontsize = 12)

ax.tick_params(lablesize = 5)

mpl.show()
