
import pandas as pd

# Read magnetometer data
data = pd.read_csv("sensor_data/magnetometer_data.csv")

print("MAGNETOMETER DATA")
print("=" * 40)

for index, row in data.iterrows():

    print("Record:", index + 1)
    print("Time:", row["time"], "seconds")

    print("Magnetometer X:", row["magnetometer_x"])
    print("Magnetometer Y:", row["magnetometer_y"])
    print("Magnetometer Z:", row["magnetometer_z"])

    print("-" * 40)

print("Magnetometer data reading completed!")
