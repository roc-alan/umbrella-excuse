# Umbrella excuse entry.
import os

LINE = (
    "In my defense, that gust came sideways like it owed me money, you "
    "were sprinting for a 9 a.m. meeting, and I chose one dramatic flip "
    "over dying quietly in a puddle."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
