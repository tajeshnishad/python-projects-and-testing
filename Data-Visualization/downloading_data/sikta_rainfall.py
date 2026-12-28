import matplotlib.pyplot as mpl
import csv
from pathlib import Path
from datetime import datetime

path = Path(__file__).parent/("sitka_weather_2021_full.csv")
lines = path.read_text(encoding= 'utf-8').splitlines()

reader = csv.reader(lines)
header_column = next(reader)

rainfall_datas = []
dates = []
for row in reader :
    try:
        rainfall_data = float(row[5])
        current_date = datetime.strptime(row[2],"%Y-%m-%d")
    except ValueError:
        pass
    rainfall_datas.append(rainfall_data)
    dates.append(current_date)

fig, ax = mpl.subplots()
ax.plot(dates,rainfall_datas,c='red',alpha=0.5)
ax.set_title("Sikta Rainfall")
ax.set_xlabel("Date ranges",fontsize = 10)
ax.set_ylabel("PRCP rainfall frequencies",fontsize = 10)

fig.autofmt_xdate()

mpl.show()