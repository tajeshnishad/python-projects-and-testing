import matplotlib.pyplot as mpl

x_values = [0,1,2,3,4,5,9]
y_values = [0,1,4,9,16,25,81]

mpl.style.use("seaborn-v0_8")

fig, ax = mpl.subplots()

ax.scatter(x_values,y_values,color = (0,0.8,0),s=10)
ax.plot(x_values,y_values,linewidth = 1)
ax.set_title("Squares")
ax.axis([0,10,0,90])
ax.set_xlabel("values",fontsize = 12)
ax.set_ylabel("squares of values", fontsize = 12)

mpl.show()