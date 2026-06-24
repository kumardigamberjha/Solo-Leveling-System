import requests
import json
import numpy as np
import matplotlib.pyplot as plt

url = "http://localhost:5600/api/0/buckets/aw-watcher-window_digamber-jha-OMEN-by-HP-Gaming-Laptop-16-wf1xxx/events?start=2026-06-24T00:00:00%2B05:30&end=2026-06-25T00:27:00%2B05:30&limit=-1"

r = requests.get(url)

# print(r.status_code)
# print(r.text)

# with open('event.json', 'w+') as f:
#     f.write(json.dumps(r.json(), indent=4))

dict1 = {}

for i in r.json():
    if i['duration'] > 0.5:
        if i['data']['title'] in dict1:
            dict1[i['data']['title']] += i['duration']
        else:
            dict1[i['data']['title']] = i['duration']

data_title = []
data_duration = []
for key, value in dict1.items():
    print(key, value)
    data_title.append(key)
    data_duration.append(value)

titles = np.array(data_title)
duration = np.array(data_duration)

indices = np.argsort(duration)[::-1]
print(indices)

sorted_titles = titles[indices][:60]
print(sorted_titles)

sorted_duration = duration[indices][:60]
print(sorted_duration)


fig, ax = plt.subplots(figsize=(12, 6), layout="constrained")
bars = ax.barh(sorted_titles, sorted_duration, color="#4A6FA5", edgecolor="#2A3F5D", height=0.6)
ax.grid(axis='x', linestyle="--", alpha=0.6, color="#CCCCCC")

ax.set_xlabel("Sustained Focus Accumulation (Seconds)", fontsize=11, fontweight="bold", labelpad=10)
ax.set_ylabel("Normalized Application / Window Context Strings", fontsize=11, fontweight="bold", labelpad=10)
ax.set_title("Operational Time Auditing Ledger (aw-analysis)", fontsize=14, fontweight="bold", pad=15)

ax.tick_params(axis='y', labelsize=9)

plt.show()