import os

LINE = "In 200 metres, turn left onto the road that does not exist. I am very confident about this."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8").write(LINE)
