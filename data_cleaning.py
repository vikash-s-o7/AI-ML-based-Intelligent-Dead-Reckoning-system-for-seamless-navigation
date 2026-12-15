
import pandas as pd

# Read sensor data
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

print("ORIGINAL SENSOR DATA")
print(data)

# Check missing values
print("\nMissing values:")
print(data.isnull().sum())

# Remove duplicate records
data = data.drop_duplicates()

# Fill missing numerical values with column averages
data = data.fillna(data.mean(numeric_only=True))

print("\nCLEANED SENSOR DATA")
print(data)

# Save cleaned data
data.to_csv("sensor_data/cleaned_sensor_data.csv", index=False)

print("\nSensor data cleaning completed!")
