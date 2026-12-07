import os

# One-liner entry: the GPS gives a confident instruction, then admits it is
# just as lost as the driver. It writes exactly one sentence to /output/entry.txt.
SENTENCE = "In 300 metres, turn left. I have no idea what is down there, but neither do you at this point, so let us find out together."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
