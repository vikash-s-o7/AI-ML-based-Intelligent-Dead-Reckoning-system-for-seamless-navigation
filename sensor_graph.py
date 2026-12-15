
import pandas as pd
import matplotlib.pyplot as plt

# Read sensor data
data = pd.read_csv("sensor_data/sample_sensor_data.csv")

# Create graph
plt.figure(figsize=(10, 5))

plt.plot(data["time"], data["accelerometer_x"], label="X-axis")
plt.plot(data["time"], data["accelerometer_y"], label="Y-axis")
plt.plot(data["time"], data["accelerometer_z"], label="Z-axis")

plt.title("Accelerometer Sensor Data")
plt.xlabel("Time")
plt.ylabel("Acceleration")

plt.legend()
plt.grid()

# Display graph
plt.show()
