
import json
import numpy as np
from collections import defaultdict

# 1️ Load enhanced data
with open("outputs/enhanced_tracking.json", "r") as f:
    data = json.load(f)

# 2️ Group by person ID
sequences = defaultdict(list)

for item in data:
    pid = item["id"]

    sequences[pid].append([
        item["x"],
        item["y"],
        item["dx"],
        item["dy"]
    ])

# 3️ Create fixed-length sequences
sequence_length = 10
final_sequences = []

for pid in sequences:
    seq = sequences[pid]

    for i in range(len(seq) - sequence_length):
        window = seq[i:i+sequence_length]
        final_sequences.append(window)

# 4️ Create labels (your code)
X = []
y = []

for seq in final_sequences:
    movement = np.mean([abs(step[2]) + abs(step[3]) for step in seq])

    if movement < 1:
        label = 0   # standing
    elif movement < 5:
        label = 1   # walking
    else:
        label = 2   # running

    X.append(seq)
    y.append(label)

X = np.array(X)
y = np.array(y)

print("X shape:", X.shape)
print("y shape:", y.shape)