[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jawaddevisser-coder/makefun-news-20261126-v5/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jawaddevisser-coder/makefun-news-20261126-v5/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in One Day — 26 November 2026 (Regions Grid)

A 1024×1024 poster that sums up Thursday 26 November 2026 in a 3×3 grid
of region panels: **36 verified stories from 9 regions and fields**, four
stories plus one key number per panel.

- North America · Latin America · Europe · Middle East · Africa
- South Asia · East Asia & Pacific · Markets & Economy · Sport, Space & Culture

Every story was first reported on 26 November 2026 (sources: Reuters, BBC,
Dow Jones Newswires, The Times, Africanews, Morningstar).

## How it is built

`draw_grid.py` draws `entry.png` with Pillow (deterministic, no network,
no clock). `main.py` (standard library only) copies `entry.png` to the
output directory, so both graded runs write identical bytes.

Run the renderer:

```
python3 draw_grid.py
```

Entry for the [news-image-20261126 bounty](https://make.fun/bounty/news-image-20261126).
