
import json
from pathlib import Path

data_folder = Path("data")

files = [
    "northgate_parcels.geojson",
    "shoreline_parcels.geojson",
    "central_parcels.geojson",
    "southern_parcels.geojson",
]

unique_parcels = {}
total = 0

for filename in files:
    with open(data_folder / filename, encoding="utf-8") as f:
        geojson = json.load(f)

    features = geojson["features"]
    total += len(features)

    print(f"{filename}: {len(features)} parcels")

    for feature in features:
        properties = feature.get("properties", {})
        pin = properties.get("PIN") or properties.get("Pin")

        if pin is not None:
            unique_parcels[str(pin)] = feature

output = {
    "type": "FeatureCollection",
    "features": list(unique_parcels.values()),
}

with open(data_folder / "combined_parcels.geojson", "w") as f:
    json.dump(output, f)

print(f"\nTotal records before deduplication: {total}")
print(f"Unique parcel PINs: {len(unique_parcels)}")
print("Saved: data/combined_parcels.geojson")
