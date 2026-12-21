import matplotlib.pyplot as mpl

input_values = [1,2,3,4,5,6]
squares = [1,4,9,16,25,36]

fig, ax = mpl.subplots()

ax.plot(input_values,squares,linewidth = 3)

mpl.show()