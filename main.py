"""GPS Lost One-Liner — make.fun entry.

Writes the final one-line entry to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

# The entry line: 77 characters, within the 1-200 character gate.
LINE = "In 200 metres, turn left onto the road that does not exist. Confidence: high."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
