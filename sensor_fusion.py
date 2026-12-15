
import pandas as pd

# Read sensor data
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

print("SENSOR FUSION MODULE")
print("=" * 45)

for index, row in data.iterrows():

    # Accelerometer values
    ax = row["accelerometer_x"]
    ay = row["accelerometer_y"]
    az = row["accelerometer_z"]

    # Gyroscope values
    gx = row["gyroscope_x"]
    gy = row["gyroscope_y"]
    gz = row["gyroscope_z"]

    print(f"\nRecord {index + 1}")

    print("Accelerometer:")
    print("X:", ax, "Y:", ay, "Z:", az)

    print("Gyroscope:")
    print("X:", gx, "Y:", gy, "Z:", gz)

    print("-" * 45)

print("\nBoth sensor readings combined successfully!")
