import matplotlib.pyplot as mpl

from random_walk import RandomWalk

while True:
    rw = RandomWalk()

    rw.fill_walk()
    mpl.style.use("classic")

    fig, ax = mpl.subplots()
    point_numbers = range(rw.numpoints)

    ax.scatter(rw.x_values,rw.y_values,c=point_numbers,cmap=mpl.cm.Blues,edgecolors='none',s=5)

    mpl.show()

    question = input("Do u want to continue Y/N: " )
    if question.upper() == 'Y':
        True
    else:
        exit()
