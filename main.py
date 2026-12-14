import os

LINE = "I hit snooze in my dream and it worked in real life too — terrible design, honestly."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
