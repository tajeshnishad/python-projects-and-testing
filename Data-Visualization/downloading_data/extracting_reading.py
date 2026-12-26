from pathlib import Path
import csv

path = Path(__file__).parent/("sitka_weather_07-2021_simple.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)

highes = []
for row in reader:
    high = int(row[4])
    highes.append(high)

print(highes)