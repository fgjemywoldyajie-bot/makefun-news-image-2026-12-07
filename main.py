"""make.fun entry: Sum up 7 December 2026 world news in one image.
Writes one image to /output/entry.png. Deterministic: the program copies the
image the repository holds, so both runs write the same bytes. No network.
One image, one day: 7 December 2026, named in the picture itself.
The picture editor's pick: breadth across regions and fields, readable at a glance.
"""
import os, shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")
OUT = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(SRC, dst)
print("wrote entry.png (%d bytes)" % os.path.getsize(dst))
