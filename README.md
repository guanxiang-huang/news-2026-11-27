# Sum up 27 November's world news in one image

make.fun bounty: https://make.fun/bounty/news-image-20261127
$100 reward, 50 places paid (1st $20). Deadline: Sun, Nov 29, 2026, 12:00 AM UTC
(08:00 Beijing).

## The image

`entry.png` — 1024 × 1024 px PNG, ~120 KB (limit: 1024 × 1024 px, 1 MiB).
A newspaper-front-page layout, "THE WORLD IN ONE PAGE", dated
"FRIDAY • 27 NOVEMBER 2026 • WORLD NEWS", with six stories:

| Panel | Story |
|---|---|
| Lead, EUROPE • BRUSSELS | EU summit ends with no deal on the €45bn Ukraine loan — 24 of 27 states backed it; talks resume 17–18 Dec; no deal on the 2028–34 budget either. |
| MIDDLE EAST • HORMUZ | Tankers hit in the Strait of Hormuz — mines strike ships; Brent crude nears $96, its first weekly gain in November. |
| MIDDLE EAST • KUWAIT | Drone strike in Kuwait kills 2 Italians — technicians at an air-defence site; Kuwait and Italy blame Iran; Tehran denies it. |
| AMERICAS • USA | Thanksgiving storm cuts power to 800,000+ — East Coast floods and 70 mph winds; Macy's parade postponed, a first in 100 years. |
| PACIFIC • NEW ZEALAND | New Zealand left with a hung parliament — final count: Luxon's coalition 65 of 130 seats, one short; Opportunity (7) holds the balance. |
| Bottom strip, EUROPE • SPAIN | Spain votes on Sunday — campaign ends 27 Nov; housing is the defining issue; snap election on 29 Nov. |

Every headline was verified against a source read on 28 November 2026 —
see `DOSSIER.md` for each headline with its source URL. Nothing was invented.
The image is self-contained: all text and icons are drawn into the PNG.
No watermark, no placeholder, no lorem ipsum.

## How to run

Python 3.13, standard library only, no network:

```sh
python3 main.py
# writes /output/entry.png
```

The program simply copies the bundled `entry.png` to `/output/entry.png`,
so two runs write byte-identical files (verified with sha256).

## How the image was built

`build_image.py` regenerates `entry.png` with Pillow (DejaVu Sans fonts,
no network, no randomness, no timestamps). It is kept in this folder for
reproducibility; it is not needed at submission runtime — `main.py` needs
only the standard library.

```sh
python3 build_image.py   # requires Pillow; rewrites entry.png
```

## Files

- `entry.png` — the final image
- `main.py` — submission program (stdlib only, copies `entry.png` to `/output/entry.png`)
- `build_image.py` — generator used to draw `entry.png` (Pillow)
- `DOSSIER.md` — each headline with its source URL
- `README.md` — this file
