
import math

# First GPS location
lat1 = 10.9601
lon1 = 78.0766

# Second GPS location
lat2 = 10.9610
lon2 = 78.0780

# Convert degrees into radians
lat1 = math.radians(lat1)
lon1 = math.radians(lon1)
lat2 = math.radians(lat2)
lon2 = math.radians(lon2)

# Haversine formula
dlat = lat2 - lat1
dlon = lon2 - lon1

a = (
    math.sin(dlat / 2) ** 2
    + math.cos(lat1) * math.cos(lat2)
    * math.sin(dlon / 2) ** 2
)

c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

# Earth's approximate radius in meters
radius = 6371000

distance = radius * c

print("GPS DISTANCE CALCULATION")
print("=" * 40)
print("Distance:", round(distance, 2), "meters")
print("Distance:", round(distance / 1000, 4), "kilometers")
print("Calculation completed!")
