from pathlib import Path
import json
import plotly.express as px

path = Path(__file__).parent/("all_day_explorer.geojson")
comments = path.read_text(encoding= 'utf-8')
all_eq_datas = json.loads(comments)

all_eq_dicts = all_eq_datas["features"]
mags = []
logs = []
lats = []
titles = []

for all_eq_dict in all_eq_dicts:
    try:
        mag = all_eq_dict["properties"]["mag"]
        log = all_eq_dict["geometry"]["coordinates"][0]
        lat = all_eq_dict["geometry"]["coordinates"][1]
        title = all_eq_dict["properties"]["title"]
    except: KeyError
    
    mags.append(mag)
    logs.append(log)
    lats.append(lat)
    titles.append(title)

# title = all_eq_datas["metadata"]["title"]

fig = px.scatter_geo(lon=logs,lat=lats,title="All day Explorer",hover_name=titles,color=mags,color_continuous_scale="reds")
fig.show()