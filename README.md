# THE DAILY WORLD — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/asdjiaju/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/asdjiaju/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

make.fun bounty entry: **Sum up 5 December's world news in one image**
([news-image-20261205](https://make.fun/bounty/news-image-20261205)).

## The image

A one-page newspaper, **THE DAILY WORLD**, summing up Saturday, 5 December 2026
in 36 stories across five regions (Europe 8, Middle East 7, Africa 5,
Asia-Pacific 8, Americas 8):

- **Top stories:** Trump says the US is "running Venezuela" and 65bn barrels of
  oil "belong to America"; Russian missiles hit Kyiv again, 2 killed, 11 wounded;
  a Houthi missile at Riyadh for a third night as a US F-16 goes down off Hormuz;
  Papua unrest leaves 62 dead and 11,000 displaced.
- **The day in brief:** 32 more stories in two columns, each with its region,
  source and a CONFIRMED-vs-REPORTED tag.
- **UTC timeline:** the day's six key moments, 00:39–06:29 UTC.
- **Poster band:** a new AI illustration strip (Kyiv skyline, Hormuz tanker,
  Papua street, oil pumpjacks, Gaza flooding, satellite).

Every story was verified against mainstream outlets; the full source list is
in `sources.txt`.

## Files

- `main.py` — entrypoint: copies `entry.png` to the output directory.
- `entry.png` — the 1024×1024 front page (built by `build_front.py`).
- `build_front.py` — the Pillow script that draws the front page.
- `poster.png` — the AI illustration grid the front page's band is cropped from.
- `sources.txt` — all 36 stories with their sources.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file.

## Reproduce

```sh
python3 build_front.py   # redraws entry.png (byte-identical across runs)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
