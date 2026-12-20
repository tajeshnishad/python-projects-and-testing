import matplotlib.pyplot as mtl

square = [1,4,9,16,25,36,3]

fig , ax = mtl.subplots()
ax.plot(square,linewidth=2)

ax.set_title("Square Numbers", fontsize = 24)
ax.set_xlabel("Value",fontsize = 12)
ax.set_ylabel("Square of values",fontsize = 12)

ax.tick_params(labelsize = 12)

mtl.show()