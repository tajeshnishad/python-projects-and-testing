from pathlib import Path
import matplotlib.pyplot as mpl
import csv
from date_time import datetime

path = Path(__file__).parent/("sitka_weather_2021_full.csv")
lines = path.read_text(encoding="utf-8").splitlines()

reader = csv.reader(lines)
column_header = next(reader)

highs = []
lows = []
dates = []

for row in reader:
    try:
        date = datetime.strptime(row[2],"%Y-%m-%d")
        high = int(row[7])
        low = int(row[8])

    except: ValueError
    
    dates.append(date)
    highs.append(high)
    lows.append(low)

fig, ax = mpl.subplots()
ax.plot(dates,highs,c='green',alpha= 0.5)
ax.plot(dates,lows,c='blue',alpha = 0.5)
ax.fill_between(dates,highs,lows,facecolor = 'red',alpha= 0.1)
ax.set_title("Daily high and low tmperature, 2021")

fig.autofmt_xdate()

mpl.show()