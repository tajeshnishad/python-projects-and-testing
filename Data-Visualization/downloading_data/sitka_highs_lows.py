import matplotlib.pyplot as mpl
import csv
from pathlib import Path
from datetime import datetime

path = Path(__file__).parent/("sitka_weather_2021_full.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
column_header = next(reader)

highs = []
lows = []
dates= [ ]

for row in reader:
    try:
        date = datetime.strptime(row[2],"%Y-%m-%d")
        high = int(row[7])
        low = int(row[8])
    except: ValueError
    pass

else:
    highs.append(high)
    lows.append(low)
    dates.append(date)

fig, ax = mpl.subplots()
ax.plot(dates,highs,c='green')
ax.set_title("Sikta Temp. High-Lows")
ax.set_xlabel
ax.plot(dates,lows,c="red")
fig.autofmt_xdate()
ax.fill_between(dates,highs,lows,facecolor = 'violet')
ax.set_xlabel("Date Range", fontsize = 12)
ax.set_ylabel("Temp.(F) Range")
ax.set_ylim(10,140)

mpl.show()