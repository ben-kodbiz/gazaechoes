"""export_to_json.py

Exports stories from the SQLite DB to the static site's data/stories.json
Usage: python export_to_json.py
"""
import sqlite3, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / 'phase-2' / 'db' / 'stories.db'
EXPORT_PATH = ROOT / 'data' / 'stories.json'

def main():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT id, title, location, date, summary, source, verified FROM stories ORDER BY id')
    rows = cur.fetchall()
    conn.close()
    stories = []
    for r in rows:
        stories.append({
            'id': r[0],
            'title': r[1],
            'location': r[2],
            'date': r[3],
            'summary': r[4],
            'source': r[5],
            'verified': bool(r[6])
        })
    EXPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(EXPORT_PATH, 'w', encoding='utf-8') as f:
        json.dump({'stories': stories}, f, ensure_ascii=False, indent=2)
    print('Exported', len(stories), 'stories to', EXPORT_PATH)

if __name__ == '__main__':
    main()
