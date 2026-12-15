
import pandas as pd

# Read CSV file
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

print("SENSOR ANALYSIS")
print("=" * 40)

# Calculate average acceleration
avg_x = data["accelerometer_x"].mean()
avg_y = data["accelerometer_y"].mean()
avg_z = data["accelerometer_z"].mean()

# Calculate average rotation
avg_gx = data["gyroscope_x"].mean()
avg_gy = data["gyroscope_y"].mean()
avg_gz = data["gyroscope_z"].mean()

print("\nAverage Accelerometer Values:")
print("X:", round(avg_x, 3))
print("Y:", round(avg_y, 3))
print("Z:", round(avg_z, 3))

print("\nAverage Gyroscope Values:")
print("X:", round(avg_gx, 3))
print("Y:", round(avg_gy, 3))
print("Z:", round(avg_gz, 3))

print("\nSensor analysis completed!")
