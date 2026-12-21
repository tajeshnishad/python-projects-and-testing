import matplotlib.pyplot as mpl

x_value = range(1,1001)
y_value = [x**2 for x in range(1,1001)]
mpl.style.use("seaborn-v0_8")
fig, ax = mpl.subplots()
ax.scatter(x_value,y_value,s=1)
ax.set_xlabel("values",fontsize = 12)
ax.set_ylabel("squares of values",fontsize = 12)
ax.tick_params(labelsize = 10)
ax.axis([0,1100,0,1_100_000])

mpl.show()