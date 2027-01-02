from pathlib import Path
import json

path = Path(__file__).parent/("eq_data_2.5_month.geojson")
contents = path.read_text(encoding = 'utf-8')
all_eq_data = json.loads(contents)

path = Path(__file__).parent/("redable_eq_data.geojson")
readable_content = json.dumps(all_eq_data, indent=4)
path.write_text(readable_content)