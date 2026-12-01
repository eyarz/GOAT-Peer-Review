# GOAT Peer Review

Landing page for **Dr. Gary** ([@GOATPeerReview](https://www.youtube.com/@GOATPeerReview)), the "Smarter Than a Goat" science series.

Live site: https://eyarz.github.io/GOAT-Peer-Review/

## How publishing works

1. The page is designed on the Claude Design canvas "Gary the Goat landing page".
2. Its source file is copied to `design/Main.dc.html` in this repo.
3. Every push to `main` that touches `design/`, `scripts/` or the workflow runs **Publish site**
   (`.github/workflows/publish.yml`): it runs `scripts/build.py`, which turns the design file
   into a plain `index.html`, and deploys it to GitHub Pages.

To preview locally:

```bash
python scripts/build.py design/Main.dc.html _site/index.html
open _site/index.html
```

GitHub Pages must be set to **Source: GitHub Actions** (Settings › Pages).
