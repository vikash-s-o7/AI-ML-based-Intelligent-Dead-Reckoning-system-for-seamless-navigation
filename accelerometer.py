
import pandas as pd

# Read sample sensor data
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

print("ACCELEROMETER SENSOR")
print("=" * 40)

for index, row in data.iterrows():

    x = row["accelerometer_x"]
    y = row["accelerometer_y"]
    z = row["accelerometer_z"]

    print(f"Record {index + 1}")
    print("X-axis:", x)
    print("Y-axis:", y)
    print("Z-axis:", z)
    print("-" * 30)

print("Accelerometer reading completed!")
