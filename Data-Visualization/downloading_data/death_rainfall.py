import matplotlib.pyplot as mpl
import csv
from datetime import datetime
from pathlib import Path

path = Path(__file__).parent/("death_valley_2021_full.csv")
lines = path.read_text().splitlines()

reader = csv.reader(lines)
header_column = next(reader)

dates = []
prcp_s = []

for row in reader:
    try:
        current_date = datetime.strptime(row[2],"%Y-%m-%d")
        prcp = float(row[3])
    except ValueError:
        pass
    dates.append(current_date)
    prcp_s.append(prcp)

fig, ax = mpl.subplots()
ax.plot(dates,prcp_s,c='red',alpha=0.5)
ax.set_title("Death Valley Rainfall")
ax.set_xlabel("Date ranges",fontsize = 10)
ax.set_ylabel("PRCP rainfall frequencies",fontsize = 10)

fig.autofmt_xdate()

mpl.show()