# GEOG 458 Final Project Report
## Residential Proximity to Light Rail Stations

**Author:** Rut Garcia  
**Course:** GEOG 458 — University of Washington  
**Study Area:** King County, Washington  
**Live Project:** https://rutgg.github.io/geog458-labs/final-project/index.html  
**GitHub Repository:** https://github.com/rutgg/geog458-labs/tree/main/final-project

### 1. Project Intention

My final project explores the distribution of residential land around 15 Link 1 Line light rail stations in King County, Washington, from Shoreline North/185th to Beacon Hill. My main research question is: **What percentage of the residential land surrounding each station is located within half a mile of that station?**

I chose this topic because light rail is an important transportation option for Seattle-area residents, particularly those who depend on public transit. I wanted to understand how residential development differs around stations and whether residential land is concentrated closer to some stations than others.

I created two distance buffers: 0.5 mile, representing the closer area, and 1 mile, defining a consistent study area for comparison. The half-mile distance is approximately a 10-minute walk at a typical walking speed, although actual travel times vary depending on streets, hills, and crossings.

### 2. Target Audience

My intended audience includes Seattle-area residents, prospective residents, public transit users, and people interested in urban development or transportation planning.

The interactive dashboard allows users to explore individual stations, examine surrounding areas, and compare residential land patterns without needing previous GIS experience. It also provides a starting point for understanding how residential development relates to transit infrastructure.

### 3. Design Concept and Sketch

My design concept was to create an interactive dashboard combining geographic visualization with quantitative comparisons. I wanted the main map to be the central feature, supported by station information and charts.

**Dashboard layout sketch:**

| Main interactive map | Information panels |
|---|---|
| Station locations and distance buffers | Station selection and layer controls |
| Small supplementary overview map | Selected station percentage |
| Street-level exploration | Explanation of distance measurements |

**Below the map:** Two side-by-side charts comparing residential land percentages and land area in hectares.

I chose teal for the 0.5-mile buffer, coral for the 1-mile buffer, and dark navy for station markers. A light basemap helps distinguish the geographic features, while the supplementary map provides an overview of all station locations.

I also included options to turn map layers on and off, making it easier to focus on specific information. Selecting a station updates the map and its percentage, while the charts allow users to compare results across the entire study area. These interactions were important because I wanted users to explore the data rather than simply view a static map.

### 4. Data and Workflow

My main data sources were King County GIS Parcel Area polygons and King County Assessor records. I also prepared a CSV file containing the locations of the 15 selected stations.

Because the countywide parcel dataset was large, I downloaded four geographic sections covering different parts of the study area. Using Python, I combined 220,279 downloaded parcel records and removed duplicates, resulting in 168,832 unique parcel PINs.

Next, I joined the parcel polygons to assessor records using their parcel identification numbers and identified 153,450 residential parcels based on present-use codes.

I used GeoPandas and Shapely to create 0.5-mile and 1-mile buffers around each station, using a projected coordinate system (UTM Zone 10N) for distance and area calculations. I then measured the residential land intersecting each buffer, combining overlapping geometries to avoid double-counting land.

The coverage percentage was calculated as:

**Residential land within 0.5 mile ÷ residential land within 1 mile × 100**

Finally, I exported the results to CSV and used Mapbox GL JS to create the interactive maps. Chart.js was used to display residential land coverage percentages and land area in hectares.

### 5. Findings and Interpretation

My preliminary results show noticeable differences in residential land distribution across stations. Beacon Hill has the highest percentage of residential land within half a mile (43.15%), while SODO has the lowest (1.35%).

These differences may reflect surrounding land uses. Beacon Hill includes residential neighborhoods close to the station, while SODO contains substantial industrial and commercial development, which may contribute to its lower percentage.

The second chart also demonstrates that a higher percentage does not necessarily mean a larger total amount of residential land. For example, Shoreline North/185th has considerably more residential land within its full one-mile study area than Beacon Hill, despite having a lower percentage concentrated near the station.

Together, the charts reveal both the relative concentration and total area of residential land around stations. However, these results do not directly measure population, actual walking accessibility, or transit equity.

An interesting aspect of the results is that neighboring stations do not always have similar percentages. This suggests that residential land patterns can change along the same transit line. Rather than assuming that all station areas are alike, the map encourages users to examine the local geographic context of each station.

### 6. Challenges and Reflection

One of my biggest challenges was managing the geographic datasets. My initial parcel download did not cover the entire study area, so I had to obtain additional sections, combine them, and remove duplicates before completing the analysis.

I also encountered difficulties developing the interactive dashboard, particularly with positioning the map legend and supplementary map. Another issue occurred when a JavaScript error prevented the station information panel from displaying correctly. By inspecting the browser console, I identified the coordinate-related error and adjusted the map positioning code.

These challenges helped me understand how spatial analysis, programming, and cartographic design work together. I also learned that a map must communicate its results clearly and explain the limitations of its measurements.

### 7. Limitations and Future Improvements

The station coordinates are approximate, and full parcel coverage has not been independently validated. Residential land classifications also depend on assessor present-use codes, which may not fully represent mixed-use development.

Additionally, the buffers measure straight-line distance rather than actual walking routes. A future version could use verified station coordinates, pedestrian street networks, and population or housing affordability data to explore accessibility and equity more thoroughly.

Overall, this project strengthened my GIS and web mapping skills while demonstrating how residential development patterns vary around light rail stations.