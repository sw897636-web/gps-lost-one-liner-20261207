"""make.fun one-liner entry: "The GPS Has No Idea Where You Are".

Writes a single joke line spoken by a GPS unit to a lost driver
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

# Gate: the entry line must be 1-200 UTF-8 characters (this line is 77).
LINE = "In 200 metres, turn left onto the road that does not exist. Confidence: high."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8").write(LINE)
