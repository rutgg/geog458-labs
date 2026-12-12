
from pathlib import Path
import pandas as pd
import geopandas as gpd

# Locate our data folder
data_folder = Path(__file__).parent / "data"

# Load all station locations
stations = pd.read_csv(data_folder / "stations.csv")

# Turn station coordinates into geographic points
stations_gdf = gpd.GeoDataFrame(
    stations,
    geometry=gpd.points_from_xy(
        stations["longitude"],
        stations["latitude"]
    ),
    crs="EPSG:4326"
)

# Convert coordinates to meters for distance calculations
stations_projected = stations_gdf.to_crs("EPSG:32610")

# Create 0.5-mile and 1-mile buffers
half_mile = stations_projected.copy()
half_mile["geometry"] = stations_projected.geometry.buffer(804.672)

one_mile = stations_projected.copy()
one_mile["geometry"] = stations_projected.geometry.buffer(1609.344)

# Save the buffers as GeoJSON
half_mile.to_crs("EPSG:4326").to_file(
    data_folder / "all_half_mile_buffers.geojson",
    driver="GeoJSON"
)

one_mile.to_crs("EPSG:4326").to_file(
    data_folder / "all_one_mile_buffers.geojson",
    driver="GeoJSON"
)

print("Stations loaded:", len(stations))
print("0.5-mile buffers created:", len(half_mile))
print("1-mile buffers created:", len(one_mile))
print("All station buffers saved successfully!")

# Check parcel coverage around all eight stations
parcels = gpd.read_file(
    data_folder / "northgate_parcels.geojson"
).to_crs("EPSG:32610")

print("\nParcel coverage by station:")

for index, station in one_mile.iterrows():
    station_name = station["station"]
    study_area = station.geometry

    # Count parcels that intersect each 1-mile buffer
    parcel_count = parcels.intersects(study_area).sum()

    print(f"{station_name}: {parcel_count} parcels")
