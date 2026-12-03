import os

LINE = "Our team building exercise is a meeting about why the last team building exercise didn't build the team."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
