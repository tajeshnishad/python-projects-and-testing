import matplotlib.pyplot as mpl
import csv
from pathlib import Path
from datetime import datetime

path = Path(__file__).parent/("death_valley_2021_full.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
column_header = next(reader)

highs = []
lows = []
dates= [ ]

for row in reader:
    try:
        date = datetime.strptime(row[2],"%Y-%m-%d")
        high = int(row[6])
        low = int(row[7])
    except: ValueError
    pass

    highs.append(high)
    lows.append(low)
    dates.append(date)

fig, ax = mpl.subplots()
ax.plot(dates,highs,c='green')
ax.set_title("Death Valley Temp. High-Lows")
ax.set_xlabel
ax.plot(dates,lows,c="red")
fig.autofmt_xdate()
ax.fill_between(dates,highs,lows,facecolor = 'violet')
ax.set_xlabel("Date Range", fontsize = 12)
ax.set_ylabel("Temp.(F) Range")
ax.set_ylim(10,140)

mpl.show()