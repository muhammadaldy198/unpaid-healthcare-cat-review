import os

LINE = "Two stars: at 3am I sit on his face to check he breathes; he calls it murder, I call it unpaid healthcare."

assert 1 <= len(LINE) <= 120 and LINE.strip()
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
