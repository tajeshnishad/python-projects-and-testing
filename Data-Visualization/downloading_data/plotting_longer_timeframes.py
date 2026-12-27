import matplotlib.pyplot as mpl
from datetime import datetime
from pathlib import Path
import csv

path = Path(__file__).parent/("sitka_weather_2021_full.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_column = next(reader)

dates = []
highs = []

for row in reader:
    date = datetime.strptime(row[2],"%Y-%m-%d")
    try:
        high = int(row[7])
    except: ValueError

    highs.append(high)
    dates.append(date)

fig, ax = mpl.subplots()
ax.plot(dates,highs,color='violet')
ax.set_title("Daily High Temperatures, 2021", fontsize = 15)
ax.set_xlabel("",fontsize = 16)

fig.autofmt_xdate()

mpl.show()