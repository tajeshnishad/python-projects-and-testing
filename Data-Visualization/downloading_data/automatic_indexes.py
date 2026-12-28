import matplotlib.pyplot as mpl
from datetime import datetime
import csv
from pathlib import Path

path = Path(__file__).parent/("sitka_weather_2021_full.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
column_header = next(reader)

date_index = column_header.index("DATE")
t_max_index=column_header.index("TMAX")
t_min_index=column_header.index("TMIN")
name_index=column_header.index("NAME")

dates = []
highs = []
lows = []
place_name = " "

for row in reader :
    if not place_name:
        place_name = row[name_index]

    try:
        date = datetime.strptime(row[date_index],"%Y-%m-%d")
        high = int(row[t_max_index])
        low = int(row[t_min_index])
    except: ValueError
    pass
    dates.append(date)
    highs.append(high)
    lows.append(low)

fig, ax = mpl.subplots()
ax.plot(dates,highs)
ax.plot(dates,lows)
fig.autofmt_xdate()
ax.set_title(f"Daily High and Low Temperatures, 2021\n{place_name}")

mpl.show()