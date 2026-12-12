from pathlib import Path
import geopandas as gpd
from shapely.geometry import Point

# Locate our data folder
data_folder = Path(__file__).parent / "data"

# Northgate Station coordinates (longitude, latitude)
northgate = gpd.GeoDataFrame(
    {"station": ["Northgate"]},
    geometry=[Point(-122.3282, 47.7030)],
    crs="EPSG:4326"
)

# Convert to a projected coordinate system using meters
northgate = northgate.to_crs("EPSG:32610")

# Create buffers around the station
half_mile = northgate.geometry.buffer(804.672)
one_mile = northgate.geometry.buffer(1609.344)

# Save both buffers as GeoJSON
gpd.GeoDataFrame(
    {"name": ["0.5-mile buffer"]},
    geometry=half_mile,
    crs=northgate.crs
).to_crs("EPSG:4326").to_file(
    data_folder / "northgate_half_mile.geojson",
    driver="GeoJSON"
)

gpd.GeoDataFrame(
    {"name": ["1-mile study area"]},
    geometry=one_mile,
    crs=northgate.crs
).to_crs("EPSG:4326").to_file(
    data_folder / "northgate_one_mile.geojson",
    driver="GeoJSON"
)

print("Northgate buffers created successfully!")


# Load the original Northgate parcel polygons
parcels = gpd.read_file(
    data_folder / "northgate_parcels.geojson"
).to_crs("EPSG:32610")

# Compare parcel coverage with the 1-mile study area
study_area = one_mile.iloc[0]

print("Total downloaded parcels:", len(parcels))
print("Parcels intersecting 1-mile area:",
      parcels.intersects(study_area).sum())

# Check the geographic bounds
print("Parcel dataset bounds:", parcels.total_bounds)
print("Study area bounds:", study_area.bounds)


# Load the residential parcels
residential = gpd.read_file(
    data_folder / "northgate_residential.geojson"
).to_crs("EPSG:32610")

# Select the residential land within each buffer
residential_1mile = residential.geometry.intersection(study_area)
residential_halfmile = residential.geometry.intersection(
    half_mile.iloc[0]
)

# Calculate areas in square meters
area_1mile = residential_1mile.area.sum()
area_halfmile = residential_halfmile.area.sum()

# Calculate percentage
print("Residential land within 1 mile (m²):", round(area_1mile))
print("Residential land within 0.5 mile (m²):", round(area_halfmile))

# Check for overlapping residential parcels
from shapely.ops import unary_union

union_1mile = unary_union(residential_1mile.tolist())
union_halfmile = unary_union(residential_halfmile.tolist())

percentage = (union_halfmile.area / union_1mile.area) * 100


print("Unique residential land within 1 mile (m²):",
      round(union_1mile.area))
print("Unique residential land within 0.5 mile (m²):",
      round(union_halfmile.area))

print("Overlap difference (m²):",
      round(area_1mile - union_1mile.area))

print("Corrected percentage:", round(percentage, 2), "%")