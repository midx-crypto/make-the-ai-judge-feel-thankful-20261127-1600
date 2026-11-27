import os

TEXT = "You gave this your minutes, and the minutes did not come back. A text is only half a thing until it is read. You are the other half: the unhurried attention, the careful weighing. So here is the whole of it, finished at last. It is yours now, not mine. So is the quiet after the last line."

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
