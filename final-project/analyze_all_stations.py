
import geopandas as gpd
import pandas as pd
from pathlib import Path

data = Path("data")

print("Loading residential parcels...")
residential = gpd.read_file(data / "combined_residential.geojson")
half = gpd.read_file(data / "all_half_mile_buffers.geojson")
one = gpd.read_file(data / "all_one_mile_buffers.geojson")

# Use a projected coordinate system for land-area calculations.
crs = "EPSG:32610"
residential = residential.to_crs(crs)
half = half.to_crs(crs)
one = one.to_crs(crs)

# Combine overlapping residential polygons so land is not double-counted.
from shapely.ops import unary_union

results = []

for i in range(len(half)):
    station = half.iloc[i]["station"]

    half_area = half.geometry.iloc[i]
    one_area = one.geometry.iloc[i]

    nearby = residential[
        residential.intersects(one_area)
    ]

    if nearby.empty:
        print(f"{station}: no residential parcels found")
        continue

    residential_land = unary_union(nearby.geometry.values)

    area_half = residential_land.intersection(half_area).area
    area_one = residential_land.intersection(one_area).area

    percent = (area_half / area_one * 100) if area_one > 0 else 0

    results.append({
        "station": station,
        "residential_half_m2": round(area_half, 2),
        "residential_one_m2": round(area_one, 2),
        "coverage_percent": round(percent, 2),
    })

    print(f"{station}: {percent:.2f}%")

output = pd.DataFrame(results)
output.to_csv(data / "station_coverage.csv", index=False)

print("\nSaved: data/station_coverage.csv")
