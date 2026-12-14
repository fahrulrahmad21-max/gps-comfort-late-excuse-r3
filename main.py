import os

LINE = "Sorry I'm late: my GPS said 'recalculating' so many times I assumed we were both lost and stopped to comfort it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
