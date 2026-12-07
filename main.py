# Drop It Like It's Prod (u-cukimbekk-drop-it-like-it-s-prod-97590611)
# Writes one excuse line to /output/entry.txt.
# Gate (RULES.txt): entry.txt must be UTF-8 text of 1-280 chars, not only whitespace.
import os

LINE = "Good news: the production database isn't gone. Bad news: my backup was a sticky note, and the sticky note was stuck to the production database."

assert LINE.strip(), "line must not be blank"
assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
