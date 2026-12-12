# Pit Lane Archive (F1 Stats)

A personal learning project: a Formula 1 statistics site. Search a Grand Prix and see what happened.

## How the site is made

1. **Data** – `scripts/fetch2026.py 2 3 4 5` downloads rounds from Jolpica F1 and OpenF1 into `data/2026/rN.txt`. `scripts/fetch_sprint2026.py` adds sprint results.
2. **Design pages** – `scripts/gen_race2026.py` and `scripts/gen_compact2026.py` write the pages for the design canvas (`design/*.dc.html`).
3. **Web pages** – `tools/build_site.py design public` turns the design pages into plain web pages in `public/` (no canvas runtime needed). Hand-written pages and fonts live in `static/` and `templates/`.
4. **Link previews** – `tools/make_og.py` (run locally after a build) draws a 1200×630 card for every page into `static/og/`; `build_site.py` adds the Open Graph tags that point to them, so a shared link shows a designed preview. Re-run it when pages are added or change.
5. **Publishing** – Cloudflare Workers (static assets) builds and serves `public/` on every push to `main`. Settings: `wrangler.jsonc`.

## Addresses
- `/` home with search
- `/2026` season grid
- `/2026/<grand-prix>` race pages (australia, china, japan, miami, canada, monaco, great-britain)

## Credits
Race data: Jolpica F1 (Ergast successor) and OpenF1 – non-commercial use with credit. Track outlines: f1-circuits by Tomislav Bacinger (MIT). Font: Inter (SIL Open Font License, `static/fonts/Inter-LICENSE.txt`). Not affiliated with Formula 1.
