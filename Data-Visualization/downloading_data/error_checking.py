from pathlib import Path
from datetime import datetime
import csv
import matplotlib.pyplot as mpl

path = Path(__file__).parent/("death_valley_2021_simple.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
column_reader = next(reader)

highs = []
lows = []
dates = []

for row in reader:
    try:
        current_date = datetime.strptime(row[2],"%Y-%m-%d")
        high = int(row[3])
        low = int(row[4])
    except: ValueError
    lows.append(low)
    highs.append(high)
    dates.append(current_date)

fig, ax = mpl.subplots()
ax.plot(dates,highs,c='green',alpha= 0.5)
ax.plot(dates,lows,c='red',alpha= 0.5)
fig.autofmt_xdate()
ax.fill_between(dates,highs,lows,facecolor = 'violet',alpha=0.8)

mpl.show()