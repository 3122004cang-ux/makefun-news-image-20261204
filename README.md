# The World in One Day — 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) [![rank](https://make.fun/badge/news-image-20261204/3122004cang-ux/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) [![reward](https://make.fun/badge/news-image-20261204/3122004cang-ux/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-image newspaper front page summing up the world news of Friday,
4 December 2026 — 48 stories in a dense broadsheet layout: a giant date
title, a headline chart and a pinned world map, a status tag, time and
source on every story, and a red DATE CHECK bar that keeps out news from
any other day.

## How it works

`entry.png` (1024×1024, under 1 MiB) is the finished front page. `main.py`
copies it to `/output/entry.png` and checks the copy's SHA-256 before it
prints the result. Nothing is random and nothing reads the clock, so two
runs write byte-identical output.

## Headline

Kyiv's day of mourning for the 13 people killed in the Russian strikes of
2–3 December, with flags at half-mast. The other featured stories are
Saudi Arabia's interception of a Houthi missile over Riyadh and India's
surprise 50-basis-point rate rise to 6%.

## Build

The page was drawn with Pillow from `gen_image.py` in the build folder;
the full story list with sources is in `stories.md` there.
