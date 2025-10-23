-- SQLite schema for Echoes of Gaza stories
CREATE TABLE IF NOT EXISTS stories (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  location TEXT,
  date TEXT,
  summary TEXT,
  source TEXT,
  verified INTEGER DEFAULT 0
);
