"""make.fun one-liner entry: a GPS unit's joke line.

Writes the single GPS-spoken line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

# Gate: 1-200 characters; the line is 77.
LINE = "In 200 metres, turn left onto the road that does not exist. Confidence: high."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
