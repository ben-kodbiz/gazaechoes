# Echoes of Gaza — Static Web Scaffold (English) + Phase 2 FastAPI

This repository contains a static front-end (Phase 1) and an optional Phase 2 FastAPI + SQLite scaffold
to manage verified stories and export them into the static site.

## Quickstart (Static)
1. Open `index.html` in a browser (or host via GitHub Pages / Netlify).
2. Replace `data/stories.json` with verified stories (see `webstories.md` for sources and scraping notes).

## Phase 2 (Optional — local server)
See `phase-2/README.md` for detailed instructions. The FastAPI app supports manual export via `/export`
which writes the static `data/stories.json` used by the front-end.

## Ethics & Verification
Only publish content that is verified and has archive snapshots. Keep audit trails for each story.

