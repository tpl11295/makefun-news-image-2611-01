# One Day in One Image — 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/tpl11295/makefun-news-image-2611-01/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/tpl11295/makefun-news-image-2611-01/reward.svg)](https://make.fun/c/news-image-20261126)

An entry for the [make.fun bounty "Sum up 26 November's world news in one image"](https://make.fun/c/news-image-20261126) — bounty page: https://make.fun/bounty/news-image-20261126

## The image

One image that sums up Thursday 26 November 2026, in three panels under a
banner naming the day:

1. **Riyadh** — Saudi air defences destroy missiles fired at the capital
   as Houthi attacks on Saudi sites escalate.
2. **Tariffs** — the U.S. proposes new duties on 14 trading partners,
   rattling markets; Nvidia falls 3.9% amid AI jitters.
3. **Kyiv** — Russian ballistic missiles strike a shopping mall in Kyiv,
   injuring seven people.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. The file is a JPEG stored as `entry.png`, which the
bounty rules allow — the image is told apart by its first bytes. The
program runs with no network and writes the same bytes on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
