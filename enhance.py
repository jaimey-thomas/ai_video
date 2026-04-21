import json

# Load tracking data
with open("outputs/tracking.json", "r") as f:
    tracking_data = json.load(f)

last_positions = {}
enhanced_data = []

for item in tracking_data:
    pid = item["id"]

    if pid in last_positions:
        prev_x, prev_y = last_positions[pid]

        dx = item["x"] - prev_x
        dy = item["y"] - prev_y
    else:
        dx, dy = 0, 0

    last_positions[pid] = (item["x"], item["y"])

    item["dx"] = dx
    item["dy"] = dy

    enhanced_data.append(item)

# Save enhanced data
with open("outputs/enhanced_tracking.json", "w") as f:
    json.dump(enhanced_data, f, indent=4)

print("Enhanced tracking file created!")