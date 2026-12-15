
import pandas as pd

# Read sample sensor data
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

print("GYROSCOPE SENSOR")
print("=" * 40)

for index, row in data.iterrows():

    gx = row["gyroscope_x"]
    gy = row["gyroscope_y"]
    gz = row["gyroscope_z"]

    print(f"Record {index + 1}")
    print("X-axis Rotation:", gx)
    print("Y-axis Rotation:", gy)
    print("Z-axis Rotation:", gz)
    print("-" * 30)

print("Gyroscope reading completed!")
