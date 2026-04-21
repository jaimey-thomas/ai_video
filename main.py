from ultralytics import YOLO
import cv2
import json
import os

# Load model
model = YOLO("yolov8n.pt")

# Open video
cap = cv2.VideoCapture("data/video.mp4")

tracking_data = []
frame_no = 0

os.makedirs("outputs", exist_ok=True)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Run tracking
    results = model.track(frame, persist=True)

    for r in results:
        boxes = r.boxes

        for box in boxes:
            cls = int(box.cls[0])
            obj = model.names[cls]

            track_id = int(box.id[0]) if box.id is not None else -1

            # Bounding box
            x1, y1, x2, y2 = box.xyxy[0]

            # Center point
            cx = float((x1 + x2) / 2)
            cy = float((y1 + y2) / 2)

            tracking_data.append({
                "frame": frame_no,
                "id": track_id,
                "object": obj,
                "x": cx,
                "y": cy
            })

    # Show tracking
    annotated = results[0].plot()
    cv2.imshow("Tracking", annotated)

    frame_no += 1

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

from collections import defaultdict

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

# Save data
with open("outputs/tracking.json", "w") as f:
    json.dump(tracking_data, f, indent=4)

print("Tracking complete!")