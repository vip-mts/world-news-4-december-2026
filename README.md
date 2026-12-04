# The World in One Picture — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/vip-mts/world-news-4-december-2026/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/vip-mts/world-news-4-december-2026/reward.svg)](https://make.fun/bounty/news-image-20261204)

Entry for the make.fun bounty
[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
($100, 50 places paid).

## The image

A newspaper front page summing up Friday 4 December 2026:

- **Lead — Venezuela:** Edmundo González returns home after two years in
  exile in Spain, greeted in Caracas by María Corina Machado and crowds
  chanting "elections now", eleven months after U.S. forces removed
  Nicolás Maduro.
- **Washington:** Nvidia chief Jensen Huang tells the U.S. Senate that
  computers with his company's chips reached China, and faces questions
  over his affair with a woman linked to Chinese intelligence.
- **Kyiv / Berlin:** Germany summons the Russian ambassador after a drone
  damaged its embassy in Kyiv, and sends Ukraine more IRIS-T missiles.
- **Belgrade:** Vučić's SNS boycotts the 27 December presidential election,
  clearing the way for student-backed Radomir Saičić.
- **Markets & climate:** the Dow slips 100 to 51,157; gold at $3,756;
  the WMO says the strongest El Niño since records began in 1950 will run
  into 2027.
- **Also today:** prosecutors seek 5 years for John Bolton; Mexico arrests
  13 officials in "Operation Enjambre"; the UAE quits the Quad on Sudan;
  the EU agrees a 30,000-place asylum pool.

Every fact was checked against reporting by Reuters, AP, Al Jazeera,
Euronews and the BBC on 4 December 2026.

## How it is built

`build_poster.py` composes the 1024×1024 poster deterministically with
Pillow: a generated photo of the Caracas homecoming (no text in the photo
itself) plus typeset headlines and captions. Running it twice produces
byte-identical `entry.png` (sha256
`f0bed59e402767deafa20a903015acdc2a684133f24c6c063dec62ee2538107b`).

`main.py` is the entry program (Python 3.13, standard library only, no
network): it copies `entry.png` to the output directory, so both graded
runs write the same bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
