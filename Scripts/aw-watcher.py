import requests
import json
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

start_time = "2026-06-24T00:00:00"
end_time = "2026-06-25T00:27:00"

start = datetime.fromisoformat(start_time)
end = datetime.fromisoformat(end_time)

time_difference = end - start
print("Time Difference: ", time_difference)

url = f"http://localhost:5600/api/0/buckets/aw-watcher-window_digamber-jha-OMEN-by-HP-Gaming-Laptop-16-wf1xxx/events?start={start_time}%2B05:30&end={end_time}%2B05:30&limit=-1"

r = requests.get(url)

dict1 = {}
total_duration = 0
deep_work_hours = 0
distracted_hours = 0

for i in r.json():
    if i['duration'] > 0.5:
        total_duration += i['duration']
        if i['data']['title'] in dict1:
            dict1[i['data']['title']] += i['duration']
        else:
            dict1[i['data']['title']] = i['duration']
    else:
        total_duration += i['duration']

data_title = []
data_duration = []
for key, value in dict1.items():
    data_title.append(key)
    data_duration.append(value)

titles = np.array(data_title)
duration = np.array(data_duration)

indices = np.argsort(duration)[::-1]

sorted_titles = titles[indices][:60]

sorted_duration = duration[indices][:60]
print("Total_duration: ", total_duration)
print("Total_duration in hour = ", (total_duration/60)/60)

# fig, ax = plt.subplots(figsize=(12, 6), layout="constrained")
# bars = ax.barh(sorted_titles, sorted_duration, color="#4A6FA5", edgecolor="#2A3F5D", height=0.6)
# ax.grid(axis='x', linestyle="--", alpha=0.6, color="#CCCCCC")

# ax.set_xlabel("Sustained Focus Accumulation (Seconds)", fontsize=11, fontweight="bold", labelpad=10)
# ax.set_ylabel("Normalized Application / Window Context Strings", fontsize=11, fontweight="bold", labelpad=10)
# ax.set_title("Operational Time Auditing Ledger (aw-analysis)", fontsize=14, fontweight="bold", pad=15)

# ax.tick_params(axis='y', labelsize=9)

# plt.show()