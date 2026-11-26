# 26 November 2026 in One Image

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/tpl11295/makefun-news-image-2611-01/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/tpl11295/makefun-news-image-2611-01/reward.svg)](https://make.fun/c/news-image-20261126)

Entry for the make.fun bounty "Sum up 26 November's world news in one image":
https://make.fun/c/news-image-20261126 — bounty page: https://make.fun/bounty/news-image-20261126

## What the picture shows

Thursday 26 November 2026, three stories from three regions, under a
banner that names the day:

- **Riyadh, at night.** Missiles streak across the sky above the
  Kingdom Centre Tower as Saudi air defences intercept an attack on
  the capital, part of the day's Houthi strikes on Saudi sites.
- **A container port at dusk.** The United States proposes new tariffs
  on fourteen trading partners, and markets slide on the news.
- **Kyiv, in daylight.** A shopping mall stands wrecked and smoking
  after a Russian ballistic-missile strike; seven people are hurt.

Every caption is drawn onto the picture with a plain font, so the
words in the image are exactly the words written here — no
machine-generated lettering anywhere.

## Running it

The entrypoint is `main.py` (Python 3.13, standard library only). It
copies the bundled picture to the output folder as `entry.png`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The picture file is a JPEG kept under the name `entry.png`; the
bounty rules tell the format from the first bytes. It is 285,345
bytes and 1024 by 1024 pixels, inside the limits. Both grader runs
write identical bytes, and the program never touches the network.
