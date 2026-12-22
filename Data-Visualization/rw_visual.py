import matplotlib.pyplot as mpl

from random_walk import RandomWalk

while True:
    rw = RandomWalk()

    rw.fill_walk()

    fig, ax = mpl.subplots()
    ax.scatter(rw.x_values,rw.y_values,c=rw.y_values,cmap=mpl.cm.Reds,s=5)

    mpl.savefig("random_walk.png",bbox_inches='tight')
    mpl.show()

    question = input("Do u want to continue Y/N: " )
    if question.upper() == 'Y':
        True
    else:
        exit()
