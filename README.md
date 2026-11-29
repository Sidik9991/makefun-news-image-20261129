# The World in One Day — Sunday 29 November 2026

A one-image broadsheet of the world's news of **Sunday 29 November
2026** — 37 dated stories, 10 regions, 15 pictured, every one
date-checked. The page was drawn deterministically with Python + PIL
by `render.py` from the validated story data in `data29.py` and is
committed here as `entry.png` (1024×1024, under 1 MiB). The graded
entrypoint is `main.ts` — Node standard library only — which checks
the committed PNG against the file rules (signature, IHDR size,
closing IEND chunk, size and dimension caps) and copies it
byte-for-byte to `/output/entry.png`. An entry for the make.fun bounty
**news-image-20261129**.

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Sidik9991/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Sidik9991/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Bounty page: https://make.fun/bounty/news-image-20261129

## What's on the page

- Giant serif masthead: **SUNDAY 29 NOVEMBER 2026**, red sub-headline
  naming the three leads, and a KPI strip of six checkable numbers
  (Spain turnout 45.7% · rial 3,000,000 per dollar · Brent $90.84 ·
  Ebola 6,000+ dead · Myanmar 70+ killed · Binance $6.3bn hack).
- **Three big pictured leads** (32% of the page), each with a key-number
  banner: Spain votes in a snap election as the far right nears power
  (turnout 45.7% by 14:00, PP ~31%, Vox ~18%); two more tankers hit
  mines in the Strait of Hormuz as the rial hits a record 3m to the
  dollar; Pakistan sends troops to defend Saudi Arabia — the first
  deployment under the Mecca pact.
- **Twelve small pictured panels** — Eisenkot ends the unity talks
  with no deal; Russia hits substations in five regions overnight;
  the Myanmar toll passes 70 in two days; Ebola deaths pass 6,000 in
  DR Congo; the UK welfare department's systems still offline after a
  cyberattack; Beach Boys co-founder Mike Love dies at 85; the Swiss
  vote to ease arms exports (54.3%); the Binance hack blamed on North
  Korea ($6.3bn); OPEC+ to hold output with Brent at $90.84; two dead
  in Bangladesh pre-vote clashes; Crete rescues about 1,000 migrants;
  the Merseyside derby drawn 1–1 and Spurs winning at Sunderland.
- A UTC timeline, a numbered pin map (15 pins, min distance 22 px), a
  counted region bar, a 22-line digest with a source printed on every
  line, and a DATE CHECK strip naming 12 stories left out because
  they belong to another day (Duterte's trial opens Monday 30 Nov;
  the rest are Friday 27 or Saturday 28 November).
- Certainty tags on every panel face (CLAIM / REPORTED / OFFICIAL),
  with the key printed once in the footer.

## How it was built

- `RESEARCH.md` / `SOURCES.md` — every lead verified from two
  independent sources; every panel and digest line carries its source.
  Spain's result did not exist yet at build time (polls closed 20:00
  Madrid), so the edition reports the vote and final polls, not a
  result.
- `data29.py` — all 37 stories, pins, KPI numbers, timeline and
  DATE CHECK items, with assertions (counts, lengths, tags) that run
  before any drawing.
- `render.py` — fresh atlas renderer. Hard audit gate: the build FAILS
  instead of truncating — any text that cannot fit its box after
  shrinking to its floor, any pin pair closer than 18 px, or a PNG
  over 1 MiB raises. Final render: AUDIT CLEAN, zero defects; min pin
  distance 22.0 px.
- `main.ts` — Node stdlib only; validates and copies `entry.png`.
  Tested three times (two output dirs, one from another working
  directory): all outputs byte-identical (sha256
  `17481f53c85c6bba720a37ee34682fd3fecd17dec3d4e79273ecebfae8d6cf26`).
