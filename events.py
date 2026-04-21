import torch
from lstm_model import model, X

labels_map = {
    0: "standing",
    1: "walking",
    2: "running"
}

model.eval()

events = []

with torch.no_grad():
    inputs = torch.tensor(X, dtype=torch.float32)
    outputs = model(inputs)

    _, predicted = torch.max(outputs, 1)

    for i, p in enumerate(predicted):
        action = labels_map[int(p)]
        events.append(f"Person is {action}")

# Save events
with open("outputs/events.txt", "w") as f:
    for e in events[:20]:
        f.write(e + "\n")

print("Events generated!")