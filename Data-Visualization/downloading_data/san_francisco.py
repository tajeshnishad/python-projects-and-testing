import matplotlib.pyplot as mpl
import csv
from pathlib import Path
from datetime import datetime

path = Path(__file__).parent/("san_francisco_full.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_column = next(reader)

highs = []
lows = []
dates = []

for row in reader:
    try:
        high = int(row[5])
        low = int(row[6])
        date = datetime.strptime(row[2],"%Y-%m-%d")
    except: ValueError
    
    dates.append(date)
    highs.append(high)
    lows.append(low)

fig, ax = mpl.subplots()
ax.set_title("San Francisco weather updates 2021-27")
ax.plot(dates,highs)
ax.plot(dates,lows)
ax.fill_between(dates,highs,lows,facecolor='green',alpha=0.5)
ax.set_xlabel("Date Range")
ax.set_ylabel("Tem.(F) Range")

fig.autofmt_xdate()

mpl.show()