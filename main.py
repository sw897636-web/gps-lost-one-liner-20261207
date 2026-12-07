import os

LINE = "Destination reached. From now on, this is home. I don't believe in wrong turns."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8").write(LINE)
