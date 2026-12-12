from pathlib import Path
import json
import pandas as pd

# Locate our project data folder
data_folder = Path(__file__).parent / "data"

# Find the two downloaded datasets
geojson_file = data_folder / "combined_parcels.geojson"
csv_file = next(data_folder.glob("PARCEL_EXTR_213_*.csv"))

# Load the parcel boundaries
with open(geojson_file, "r") as file:
    parcels = json.load(file)

# Load the assessor property information
assessor = pd.read_csv(csv_file, dtype={"Pin": str}, low_memory=False)

# Check that everything loaded
print("Parcel polygons:", len(parcels["features"]))
print("Assessor records:", len(assessor))
print("PIN column exists:", "Pin" in assessor.columns)
print("Present use column exists:", "Present use" in assessor.columns)


# Match assessor records to parcels using PIN
assessor["Pin"] = assessor["Pin"].astype(str).str.strip()

use_by_pin = (
    assessor.drop_duplicates(subset="Pin")
    .set_index("Pin")["Present use"]
    .to_dict()
)

# Residential property-use codes
residential_codes = {
    2, 3, 4, 5, 6, 7, 8, 9,
    11, 16, 17, 18, 20, 25, 29, 38, 48
}

residential_features = []
matched_count = 0

for feature in parcels["features"]:
    pin = str(feature["properties"].get("PIN", "")).strip()
    present_use = use_by_pin.get(pin)

    if pd.notna(present_use):
        matched_count += 1

    if pd.notna(present_use) and int(present_use) in residential_codes:
        feature["properties"]["PRESENTUSE"] = int(present_use)
        residential_features.append(feature)

# Save residential parcels to a smaller GeoJSON
residential_geojson = {
    "type": "FeatureCollection",
    "features": residential_features
}

output_file = data_folder / "combined_residential.geojson"

with open(output_file, "w") as file:
    json.dump(residential_geojson, file)

print("Matched parcels:", matched_count)
print("Residential parcels:", len(residential_features))
print("Saved:", output_file.name)
