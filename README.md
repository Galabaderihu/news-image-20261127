# Sum up 27 November's world news in one image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Galabaderihu/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Galabaderihu/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun bounty **“Sum up 27 November's world news in one image”**
(`news-image-20261127`, $100 in USDC, 50 paid places, ends 29 Nov 2026 00:00 UTC).

## What the image shows

A one-page newspaper front page for Friday 27 November 2026 — “The World
Today” — with the day's stories:

- **Lead — The Gulf** — Two tankers hit mines near the Strait of Hormuz
  and catch fire; Brent crude jumps toward $98 and one seafarer is dead.
- **Europe — Brussels deadlock** — EU leaders end a 12-hour summit with
  no deal on the 2028–34 budget or a €45bn loan for Ukraine.
- **America — Dark Thanksgiving** — Storms cut power to nearly a million
  Americans; 600,000 are still without electricity on Friday morning.
- **Elsewhere today** — Russia fires 155 drones at Ukraine overnight
  (110 downed); Shanghai stocks post their biggest one-day gain in two
  years (+3.7%); Israeli strikes kill 10 in Gaza, including a senior
  Hamas official; New Zealand's parliament deadlocks, its coalition one
  seat short of a majority.

News checked on 27 Nov 2026 against that day's reporting.

## How it runs

```sh
python3 main.py
```

Writes `/output/entry.png` (1024×1024 PNG, under 1 MiB). The program uses
only the Python standard library, no network, and copies `asset.png`
byte-for-byte, so two runs always produce identical bytes. Before writing
anything, it parses the stored page's PNG header and trailer (signature,
IHDR dimensions, closing IEND chunk) and refuses anything outside the
1 MiB and 1024×1024 limits, then publishes through a temporary
neighbouring file renamed into place, so a reader never sees a
half-written page. The front page itself was typeset with Pillow while
this entry was being produced; the finished page is what ships here, and
no drawing step is needed when the entry runs.

## Licence

MIT — see `LICENSE`.
