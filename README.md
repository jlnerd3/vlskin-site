# vlskin.la

Vanessa's VL Skin website, hosted on Netlify.

- `publish/` — the live site. Netlify serves this folder as-is; every push to `main` goes live in about a minute.
- `build.py` — generates the page HTML into `publish/`. Run `./build.sh` after editing it.
- Booking runs on Square; the intake form posts to a Google Form whose answers land as Docs in vlskin.la@gmail.com's Drive.
