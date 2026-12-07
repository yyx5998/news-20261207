# The World in One Day — Monday 7 December 2026

[![make.fun](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/yyx5998/news-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/yyx5998/news-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207)

Entry for the make.fun competition
[Sum up 7 December's world news in one image](https://make.fun/bounty/news-image-20261207):
a program that writes one image of the day's news to `/output/entry.png`.

## The image

A newspaper front page, **"THE WORLD IN ONE DAY — Monday 7 December 2026"**,
drawn from scratch with Python/PIL (no photos, no network). Six stories from
7 December 2026:

1. **Two more tankers hit mines in the Strait of Hormuz** — Iran claims fresh
   blasts and fires; the U.S. says it destroyed an Iranian mine-laying drone boat.
2. **Israel kills Hamas military chief in Gaza strike** — Nafiz Sobaih and three
   commanders die in a pre-dawn raid on Gaza City.
3. **Houthi drone hits Riyadh's Faisaliah Tower** — the landmark skyscraper is
   struck a day after the rebels threatened it; no injuries.
4. **Le Pen and Meloni meet in Rome after a decade** — Europe's right seeks a
   Paris–Madrid–Rome bloc ahead of 2027 votes.
5. **Ebola aid drivers killed in Congo attack** — the WHO warns fighting is
   derailing the fastest-growing Ebola outbreak on record.
6. **Venezuela's leader urges an end to violence** — Delcy Rodríguez appeals
   for calm after María Corina Machado's convoy is stoned in Guanare.

Sources for every story are listed in [SOURCES.md](SOURCES.md).

## How it works

- `build_image.py` draws `entry.png` (1024×1024 PNG, under 1 MiB).
- `main.py` (Python 3.13, the entrypoint) copies `entry.png` to
  `/output/entry.png`, first checking the PNG magic bytes and the IHDR
  dimensions (must be exactly 1024×1024), then verifying the written copy's
  SHA-256 matches the source. It runs with no network and writes identical
  bytes on every run.

```sh
python3 build_image.py   # redraw entry.png
python3 main.py          # write /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
