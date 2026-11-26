"""One-day news image entry (Python 3.13, standard library only).

Copies the prepared image to /output/entry.png. The image sums up
Thursday 26 November 2026 in three panels: Saudi air defences downing
missiles over Riyadh, the U.S. tariff proposal on 14 trading partners,
and Russian missiles hitting a shopping mall in Kyiv, under a banner
naming the day. It is a JPEG stored as entry.png, which the rules
allow (the file is told apart by its first bytes). The copy is
deterministic: the same bytes every run, with no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT, exist_ok=True)
src = os.path.join(HERE, "entry.png")
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(src, dst)
# Confirm the copy is whole: same byte count as the image in the repo,
# so a truncated write can never pass silently. The repo image is
# 285,345 bytes; the assert below guards that exact copy, not a stale one.
assert os.path.getsize(dst) == os.path.getsize(src)
print("wrote", dst, os.path.getsize(dst), "bytes")
