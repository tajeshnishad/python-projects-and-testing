import matplotlib.pyplot as mpl

mpl.style.use("Solarize_Light2")

x_values = [0,1,2,3,4,5]
y_values = [0,1,8,27,64,125]

fig, ax = mpl.subplots()
ax.scatter(x_values,y_values,s=5)
ax.plot(x_values,y_values,linewidth=1)
mpl.title("Cubes")
ax.set_xlabel("values",fontsize = 12)
ax.set_ylabel("cube of values",fontsize = 12)

print("\n")

x_value = range(1,5001)
y_value = [x**3 for x in range(1,5001)]

fig, az= mpl.subplots()
az.scatter(x_value,y_value,c=y_value,cmap=mpl.cm.Purples,s=5)

mpl.title("Cubes",fontsize=20)
az.set_xlabel("Values",fontsize=12)
az.set_ylabel("Cube of Values", fontsize = 12)
# az.axis([0,5000,0,5000_000_000_00])

mpl.show()

print("\n")

# 15-2) Colored Mapping 

mpl.style.use("seaborn-v0_8-poster")
x__values = range(1,100)
y__values = [x**11 for x in range(1,100)]

fig, asd = mpl.subplots()
mpl.scatter(x__values,y__values,c = y__values,cmap=mpl.cm.Reds,s=20)

asd.set_title("11 Times")
asd.set_xlabel("Values",fontsize = 12)
asd.set_ylabel("Values 11 times",fontsize = 12)
mpl.show()