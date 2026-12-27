import matplotlib.pyplot as mpl
import csv
from pathlib import Path
from datetime import datetime

path = Path(__file__).parent/("sitka_weather_2021_full.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_column = next(reader)

highs = []
lows = []
dates = []

for row in reader :
    current_date = datetime.strptime(row[2],"%Y-%m-%d")
    try:
        high = int(row[7])
        low = int(row[8])
    except: ValueError

    dates.append(current_date)
    highs.append(high)
    lows.append(low)

fig, ax = mpl.subplots()
ax.plot(dates,highs,color = "violet")
ax.plot(dates,lows,color= "red")

fig.autofmt_xdate()

mpl.show()