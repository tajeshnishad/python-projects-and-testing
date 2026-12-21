import matplotlib.pyplot as mpl

print(mpl.style.available)

x_value = range(1,101)
y_value = [x**3 for x in range(1,101)]
mpl.style.use("Solarize_Light2")

fig, ax = mpl.subplots()
ax.scatter(x_value,y_value,s=5)
ax.axis([0,1001,0,1_000_000_000])
ax.ticklabel_format(style='plain')

mpl.show()