"""make.fun one-liner entry: a GPS unit's joke line, written to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

# Gate: entry line must be 1-200 characters; this line is 77.
LINE = "In 200 metres, turn left onto the road that does not exist. Confidence: high."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8").write(LINE)
