from pathlib import Path
import json
import plotly.express as px

path = Path(__file__).parent/("eq_data_2.5_month.geojson")
contents = path.read_text(encoding='utf-8') 
all_eq_data = json.loads(contents)

all_eq_dict = all_eq_data["features"]

mags =[]
logs = []
lats = []
eq_titles = []
for eq_dict in all_eq_dict:
    try:
        mag = eq_dict["properties"]["mag"]
        log = eq_dict["geometry"]["coordinates"][0]
        lat = eq_dict["geometry"]["coordinates"][1]
        title = eq_dict["properties"]["title"]
    except: KeyError
    pass

    mags.append(mag)
    logs.append(log)
    lats.append(lat)
    eq_titles.append(title)

fig = px.scatter_geo(lat= lats,lon=logs,size=mags,title="Global Earthquake",color=mags,color_continuous_scale="turbo",labels={"colors":"Magnitudes"},projection="natural earth",hover_name=eq_titles)
fig.show()