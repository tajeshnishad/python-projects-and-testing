from pathlib import Path
import json
import plotly.express as px

path = Path(__file__).parent/("all_week.geojson")
contents = path.read_text(encoding='utf-8')
all_eq_dicts = json.loads(contents)

all_eq_datas = all_eq_dicts["features"]

mags,logs,lats,titles = [],[],[],[]

for all_eq_data in all_eq_datas:
    try:
        mag = all_eq_data['properties']['mag']
        log = all_eq_data['geometry']['coordinates'][0]
        lat = all_eq_data['geometry']["coordinates"][1]
        title = all_eq_data["properties"]["title"]
    except: KeyError
    pass

    mags.append(mag)
    logs.append(log)
    lats.append(lat)
    titles.append(title)

title = all_eq_dicts["metadata"]["title"]

fig = px.scatter_geo(lon=logs,lat=lats,hover_name=titles,color=mags,color_continuous_scale="thermal",title = title)
fig.show() 