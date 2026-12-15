
import pandas as pd

# Read sensor data
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

print("VELOCITY CALCULATION")
print("=" * 40)

velocity = 0.0
previous_time = data["time"].iloc[0]

for index, row in data.iterrows():

    current_time = row["time"]
    time_difference = current_time - previous_time

    acceleration = row["accelerometer_x"]

    velocity = velocity + acceleration * time_difference

    print("Record:", index + 1)
    print("Time:", current_time, "seconds")
    print("Estimated velocity:", round(velocity, 3), "m/s")
    print("-" * 40)

    previous_time = current_time

print("Velocity calculation completed!")
