# Read events
with open("outputs/events.txt", "r") as f:
    events = f.readlines()

# Simple story generation
story = "In the video, a person is observed. "

actions = [e.strip() for e in events[:15]]

if "running" in " ".join(actions):
    story += "The person shows fast movement at times. "

if "walking" in " ".join(actions):
    story += "Mostly, the person is walking normally. "

if "standing" in " ".join(actions):
    story += "There are moments where the person pauses. "

print(story)