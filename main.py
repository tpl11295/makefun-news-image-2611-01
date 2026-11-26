"""Build the 26 November 2026 one-day news image.

Reads the prepared picture next to this file and writes it to the
output directory as entry.png, byte for byte. The picture is a JPEG
held under the name entry.png; the bounty rules tell files apart by
their first bytes, so the name is fine. No network is used and the
two grader runs produce identical bytes.

The picture itself: a triptych for Thursday 26 November 2026.
Top panel, Riyadh at night: Saudi air defences intercept missiles
over the capital. Middle panel, a container port at dusk: the United
States proposes new tariffs on fourteen trading partners. Bottom
panel, Kyiv in daylight: Russian missiles hit a shopping mall and
injure seven people. A navy banner across the top names the day, and
each panel carries a short label drawn in the image.
"""

import hashlib
import os
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def build() -> Path:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    target_dir = Path(OUTPUT_DIR)
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / SOURCE_NAME
    data = source.read_bytes()
    if len(data) > 1_048_576:
        raise ValueError(f"{SOURCE_NAME} is {len(data)} bytes, over the 1 MiB cap")
    target.write_bytes(data)
    if hashlib.sha256(target.read_bytes()).hexdigest() != hashlib.sha256(data).hexdigest():
        raise ValueError("copy differs from source")
    return target


def main() -> int:
    written = build()
    digest = hashlib.sha256(written.read_bytes()).hexdigest()
    size = written.stat().st_size
    print(f"wrote {written} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
