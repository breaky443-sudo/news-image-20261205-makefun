# Sum up 5 December's world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/breaky443-sudo/news-image-20261205-makefun/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/breaky443-sudo/news-image-20261205-makefun/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Bounty: https://make.fun/bounty/news-image-20261205

Entry for make.fun `news-image-20261205`: a program that writes one image
of the day's news to `/output/entry.png`.

## The image

A newspaper front page, **THE WORLD IN ONE DAY — SATURDAY, 5 DECEMBER
2026**, drawn with PIL (1024×1024, one PNG):

- **Hero — Bitcoin crashes below $50,000.** First time under the mark
  since August 2024, after an NSA warning (backed by eight tech companies)
  that AI advances could affect encryption in use today. Down about 15%
  this week; the crypto fear index hit a record low.
- **Supreme Court clears the Fort Hood firing-squad execution.** Nidal
  Hasan to die Saturday at 1 p.m. CT — the first US military execution
  since 1961, and the first military firing squad since WWII.
- **Bolton gets 6 months for secret notes.** The former national security
  adviser was also fined $2.25m after sending 1,000+ pages of classified
  notes to his wife and daughter.
- **Sindarov holds lead after Game 9 draw.** The World Chess Championship
  in Geneva stands at 5.5–3.5 with five games left.
- **Vance rallies Gulf states on Iran.** Qatar and the UAE will carry the
  US message to Tehran; no direct talks are planned.
- **Also in the news:** US forces sink a second IRGC sea drone in the
  Strait of Hormuz; Mamata Banerjee apologises to Bengal voters; Andhra
  and Baroda reach the Syed Mushtaq Ali Trophy final; US regulators sue
  chess chief Turlov.

## How it works

- `draw.py` draws the front page with PIL only and saves `entry.png`.
- `main.py` (Python 3.13, standard library only, no network) copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
  and checks the 1 MiB / 1024×1024 caps. Both runs write the same bytes.

```sh
python3 draw.py        # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Headlines verified against Dec 5 reporting (WSJ, BBC, Reuters, AP,
CNN, USA TODAY, Chess.com, Axios, NDTV).
