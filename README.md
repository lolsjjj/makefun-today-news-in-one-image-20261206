# The World on Sunday, 6 December 2026 — one-page front page

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/lolsjjj/makefun-today-news-in-one-image-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/lolsjjj/makefun-today-news-in-one-image-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A 1024×1024 newspaper front page summing up the world news of
Sunday, 6 December 2026, in the style of a classic broadsheet:
cream paper, black/red/navy, a flag illustration, a numbers strip,
a world map with numbered pins, and an "ALSO" footer. Built for the
make.fun bounty
[Today's News in One Image](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
("sum up Sunday 6 December 2026 in a single page").

## Stories on the page

- **Lead:** Former Army Maj. Nidal Hasan executed by firing squad at
  Fort Hood, Texas — the first U.S. military execution since 1961,
  and the first by firing squad since the Second World War. A
  14-soldier detail fired at 1:14 p.m.; he was pronounced dead at
  1:17 p.m., 17 years after he killed 13 people at the base in 2009.
- **Pakistan:** Gunmen stormed the Reko Diq copper and gold mine in
  Balochistan and seized about 30 workers. Eight hostages — one
  Australian, two South Africans, five Pakistanis — were killed
  before troops killed all seven gunmen.
- **Strait of Hormuz:** A U.S. F-16 went down and its pilot was
  rescued by an unmanned boat. Washington is probing whether
  another American jet shot it down; Iran says it seized the
  rescue boat.
- **Ukraine:** MI6 chief Blaise Metreweli told the Doha Forum that
  more than 600,000 Russian troops have been killed in Ukraine,
  with 1.6 million casualties in all.
- **Markets:** Bitcoin slid below $42,000, its lowest since early
  2024, as nearly $4 billion of leveraged bets were wiped out.
- **Numbers strip:** 26 dead in the Fujian tunnel fire · 8 hostages
  killed in Pakistan · 600,000 Russian troops killed, MI6 says ·
  $42,000, Bitcoin's low.
- **Map pins:** Fort Hood, Texas · Reko Diq, Pakistan · Strait of
  Hormuz · Fujian, China · Doha, Qatar · Kyiv, Ukraine.
- **Also:** Nvidia delays its quarterly filing over control lapses ·
  Houthis threaten Riyadh · Storms flood Gaza tent camps · U.S.
  stocks to trade 23 hours a day.

## How it was built

The front page was drawn locally with Python and Pillow and saved as
`entry.png` (1024×1024). `main.py` (Python 3.13, standard library
only) copies the bundled `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
and verifies the copy (PNG signature and file size). It runs with no
network and works when the repository is mounted read-only.

## License

MIT — see `LICENSE`.
