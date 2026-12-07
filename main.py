import os

LINE = "Destination reached. I have decided this is where you live now."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8").write(LINE)
