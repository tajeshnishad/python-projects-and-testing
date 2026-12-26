from pathlib import Path
import csv

import matplotlib.pyplot as mpl

path = Path(__file__).parent/("sitka_weather_07-2021_simple.csv")
lines = path.read_text().splitlines()

reader = csv.reader(lines)
cloumn = next(reader)

highs = []
lows= []
for row in reader:
    high = int(row[4])
    highs.append(high)
    low = int(row[5])
    lows.append(low)

fig, ax = mpl.subplots()
ax.plot(highs,color="green",linewidth=2)
ax.plot(lows,color="red",linewidth=1)
ax.set_title("Daily High temperature, July 2021",fontsize = 15)
ax.set_xlabel("",fontsize =12)
ax.set_ylabel("Temperature (F)",fontsize = 12)
ax.tick_params(labelsize = 10)

mpl.show()