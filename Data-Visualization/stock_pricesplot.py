import matplotlib.pyplot as mpl
from stock_prices import StockSim


rw = StockSim()

rw.simulate()

fig, ax = mpl.subplots()

ax.plot(rw.prices,color = 'green',linewidth=1)
mpl.show()