"""import_verified.py

Simple CLI to import a JSON file of stories into the SQLite DB.
JSON file should be an array of objects with keys:
title, location, date, summary, source, verified (true/false)

Usage:
  python import_verified.py path/to/verified_stories.json
"""
import sys, json, sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / 'db' / 'stories.db'

def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    if len(sys.argv) < 2:
        print('Usage: python import_verified.py verified.json')
        return
    src = Path(sys.argv[1])
    if not src.exists():
        print('File not found:', src)
        return
    data = load_json(src)
    if not isinstance(data, list):
        print('Expected JSON array of stories')
        return
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    for s in data:
        cur.execute('INSERT INTO stories (title, location, date, summary, source, verified) VALUES (?,?,?,?,?,?)',
                    (s.get('title'), s.get('location'), s.get('date'), s.get('summary'), s.get('source',''), int(bool(s.get('verified',False)))))
    conn.commit()
    conn.close()
    print('Imported', len(data), 'stories into', DB_PATH)

if __name__ == '__main__':
    main()
