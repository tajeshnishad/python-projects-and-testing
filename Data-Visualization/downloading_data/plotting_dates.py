from pathlib import Path
import matplotlib.pyplot as mpl
import csv
from datetime import datetime

path = Path(__file__).parent/("sitka_weather_07-2021_simple.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
column = next(reader)

dates = []
highs = []
for row in reader:
    high = int(row[4])
    current_date = datetime.strptime(row[2], "%Y-%m-%d")
    dates.append(current_date)
    highs.append(high)

fig, ax = mpl.subplots()
ax.plot(dates,highs,color='red')

fig.autofmt_xdate()

mpl.show()