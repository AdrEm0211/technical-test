# src/utils/db.py
import os, sqlite3

DEFAULT_DB = "/app/data/app.db"

def _db_path():
    
    return os.getenv("DB_PATH", DEFAULT_DB)

def get_conn():
    return sqlite3.connect(_db_path(), check_same_thread=False)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS records(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      value INTEGER NOT NULL,
      category TEXT CHECK(category IN ('bad','medium','good')) NOT NULL,
      created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """)
    conn.commit(); conn.close()
