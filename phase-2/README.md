# Phase 2 — FastAPI + SQLite (Manual Export Mode)

This folder contains a minimal FastAPI backend and tools to manage verified stories and export them
manually into the static site's `data/stories.json`.

## Contents
- `app.py` — FastAPI application. Endpoints:
  - `GET /stories` — list stories in DB
  - `POST /story` — add new story (fields: title, location, date, summary, source, verified)
  - `POST /export` — manual export: writes `data/stories.json` for the static frontend
- `db/schema.sql` — SQL schema for stories table
- `import_verified.py` — CLI script to import a JSON array of verified stories
- `utils/export_to_json.py` — CLI exporter (same as /export endpoint)

## Prerequisites
- Python 3.10+ recommended
- Install dependencies:
  ```
  pip install fastapi uvicorn
  ```

## Initialize DB (optional)
The app will auto-create the DB and table on first run. If you prefer to initialize manually:
```
sqlite3 phase-2/db/stories.db < phase-2/db/schema.sql
```

## Run the server (development)
```
uvicorn phase-2.app:app --reload
```
Open automatic docs at: `http://127.0.0.1:8000/docs`

## Add stories
- Use Swagger UI `/docs` or POST requests to `/story` to add verified stories.

## Export stories (manual)
- Option A (HTTP): POST to `/export` — this will write `data/stories.json`
- Option B (CLI): `python phase-2/utils/export_to_json.py`

## Workflow recommendation
1. Import or add verified stories into SQLite (via `import_verified.py` or `/story`).
2. Verify entries with humans.
3. Run manual export (`/export` or CLI) to update the static frontend at `data/stories.json`.
4. Commit the updated `data/stories.json` to your Git repository, then deploy static site (GitHub Pages / Netlify).

## Notes on security & hosting
- This scaffold is for local use. If you deploy FastAPI publicly, secure it (auth, TLS).
- Keep a separate archival snapshot for every published story for provenance.
