import os

# Entry for "The Robots Moved In: One-Line Joke Contest" (max 240 chars).
LINE = "My vacuum schedules its own cleaning, my fridge orders milk before I ask, and this morning the doorbell answered itself."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
