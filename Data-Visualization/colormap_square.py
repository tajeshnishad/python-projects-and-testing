import matplotlib.pyplot as mpl
x_values = range(1,1001)
y_values = [x**2 for x in range(1,1001)]

mpl.style.use("seaborn-v0_8")

fig, ax = mpl.subplots()
ax.scatter(x_values,y_values,c=y_values,cmap = mpl.cm.Blues, s=2)

# mpl.show()
mpl.savefig("/Data-Visualization/squares_plot_colormaping.png")