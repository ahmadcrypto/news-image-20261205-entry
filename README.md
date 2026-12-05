[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/competitions/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ahmadcrypto/news-image-20261205-entry/rank.svg)](https://make.fun/competitions/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ahmadcrypto/news-image-20261205-entry/reward.svg)](https://make.fun/competitions/news-image-20261205)

# World News — Saturday, 5 December 2026

A one-page newspaper front page summing up the world's news of
Saturday, 5 December 2026, for the make.fun competition
[news-image-20261205](https://make.fun/competitions/news-image-20261205).

Top story: a US F-16 went down near the Strait of Hormuz and its pilot
was rescued by a US drone boat. Also on the page: former US national
security adviser John Bolton was sentenced to six months in federal prison,
and riots linked to the Papua independence movement killed 62–64 people
in Indonesia.

## How it is made

`tools/draw.py` draws the whole page with Python and Pillow — masthead,
pictures and every word are set in code, so the text in the image is
exactly the text in that file. No network is used. `main.ts` copies the
resulting `entry.png` to `/output/entry.png` and checks it against the
gate limits (at most 1 MiB, at most 1024×1024 pixels).

```sh
python3 tools/draw.py          # regenerates entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `entry.png` — the front page (1024×1024)
- `main.ts` — copies `entry.png` to the output directory
- `tools/draw.py` — the program that draws the page
