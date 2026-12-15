
import pandas as pd

# Read sensor data from CSV file
file_path = "sensor_data/sample_sensor_data.csv"

data = pd.read_csv(file_path)

# Display sensor data
print("SENSOR DATA")
print("=" * 40)

print(data)

# Display basic information
print("\nTotal Sensor Records:", len(data))

print("\nSensor Data Summary:")
print(data.describe())
