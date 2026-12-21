import matplotlib.pyplot as mpl

mpl.style.use("Solarize_Light2")

x_values = [1,2,3,4,5]
y_values = [1,4,9,16,25]

fig, ax = mpl.subplots()
ax.scatter(x_values,y_values,s=15)           #prints = DOTS
# ax.plot(x_values,y_values,linewidth = 2)     #prints = lines

mpl.show()