from pathlib import Path
import csv
from datetime import datetime
import matplotlib.pyplot as mpl

path = Path(__file__).parent/("sitka_weather_2021_full.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_column = next(reader)

station_name = header_column.index("NAME")
station_prcp = header_column.index("PRCP")
station_date = header_column.index("DATE")

dates = []
precp = []
name = ""

for row in reader:
    if not name:
        name = row[station_name]

    try:
        date = datetime.strptime(row[station_date],"%Y-%m-%d")
        prec = float(row[station_prcp])
    except: ValueError
    pass
    dates.append(date)
    precp.append(prec)

fig, ax = mpl.subplots()
ax.plot(dates, precp,c= "violet", linewidth = 1,alpha = 1)
ax.set_title(f"Daily Rainfall, 2021\n{name}")

fig.autofmt_xdate()

mpl.show()