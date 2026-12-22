from pathlib import Path

line = "3:00 a.m. On your pillow, I bit your left eyelid. You hit yourself. I like us."
assert 1 <= len(line) <= 100
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
