import pandas as pd

data = pd.read_csv("sensor_data/sample_sensor_data.csv")

velocity = 0.0
previous_time = data["time"].iloc[0]
total_distance = 0.0

print("DISTANCE CALCULATION")
print("=" * 40)

for index, row in data.iterrows():

    current_time = row["time"]
    time_difference = current_time - previous_time

    acceleration = row["accelerometer_x"]

    velocity = velocity + acceleration * time_difference

    distance = velocity * time_difference
    total_distance += distance

    print("Record:", index + 1)
    print("Velocity:", round(velocity, 3), "m/s")
    print("Distance:", round(total_distance, 3), "m")
    print("-" * 40)

    previous_time = current_time

print("Total estimated distance:", round(total_distance, 3), "meters")