from pathlib import Path
import matplotlib.pyplot as mpl
import csv

path = Path(__file__).parent/("sitka_weather_07-2021_simple.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
columns_header = next(reader)

lows = []
highs = []

for row in reader:
    low = int(row[5])
    high = int(row[4])
    highs.append(high)
    lows.append(low)


values = [min(lows),min(highs),max(lows),max(highs)]

fig, ax = mpl.subplots()
ax.plot(values,color= "red")
print(f"Max-temp {max(highs)}")
print(f"Min-temp {min(lows)}")

print(f"Avg-temp {(sum(highs)+sum(lows))/(len(highs)+len(lows)):.2f}")
mpl.show()