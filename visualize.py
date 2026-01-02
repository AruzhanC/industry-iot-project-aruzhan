import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sensor_data.csv")

plt.figure()
plt.plot(df["time"], df["temperature"])
plt.xticks(rotation=45)
plt.title("Temperature over Time")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()
