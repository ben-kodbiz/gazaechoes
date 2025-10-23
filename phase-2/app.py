from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from pathlib import Path
import json

DB_PATH = Path(__file__).resolve().parent / 'db' / 'stories.db'
EXPORT_PATH = Path(__file__).resolve().parent.parent / 'data' / 'stories.json'
DB_PATH.parent.mkdir(parents=True, exist_ok=True)
EXPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

app = FastAPI(title='Echoes of Gaza — Phase 2 API', version='0.1')

class StoryIn(BaseModel):
    title: str
    location: str
    date: str
    summary: str
    source: str = ''
    verified: bool = False

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS stories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        location TEXT,
        date TEXT,
        summary TEXT,
        source TEXT,
        verified INTEGER DEFAULT 0
    )""")
    conn.commit()
    conn.close()

init_db()

@app.get('/stories')
def get_stories():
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
    return {'stories': stories}

@app.post('/story', status_code=201)
def add_story(s: StoryIn):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO stories (title, location, date, summary, source, verified) VALUES (?,?,?,?,?,?)',
        (s.title, s.location, s.date, s.summary, s.source, int(s.verified))
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return {'id': new_id, 'message': 'Story added. Use /export to export JSON for the static site.'}

@app.post('/export')
def export_stories():
    # Manual export endpoint: writes stories.json for static frontend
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
    # write as array (static site expects array in stories.json)
    with open(EXPORT_PATH, 'w', encoding='utf-8') as f:
        json.dump({'stories': stories}, f, ensure_ascii=False, indent=2)
    return {'exported': len(stories), 'path': str(EXPORT_PATH)}

@app.get('/')
def home():
    return {'service': 'Echoes of Gaza Phase 2 API', 'notes': 'Use POST /story to add. Use POST /export to export to static site JSON.'}
