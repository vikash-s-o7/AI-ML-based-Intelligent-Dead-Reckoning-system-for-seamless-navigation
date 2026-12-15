
import pandas as pd
import math

# Read sensor data
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

print("ACCELERATION MAGNITUDE")
print("=" * 40)

for index, row in data.iterrows():

    x = row["accelerometer_x"]
    y = row["accelerometer_y"]
    z = row["accelerometer_z"]

    # Calculate total acceleration magnitude
    magnitude = math.sqrt(x**2 + y**2 + z**2)

    print("Record:", index + 1)
    print("Acceleration Magnitude:", round(magnitude, 3), "m/s^2")
    print("-" * 40)

print("Calculation completed!")
