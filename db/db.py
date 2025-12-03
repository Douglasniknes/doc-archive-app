import sqlite3
from pathlib import Path

DB_FILE = Path("data/documents.db")

SCHEMA = '''
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    protocol_number TEXT,
    date TEXT,
    subject TEXT,
    sender TEXT,
    document_type TEXT,
    comments TEXT,
    archived_folder TEXT,
    source TEXT,
    body TEXT
);

CREATE TABLE IF NOT EXISTS attachments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    document_id INTEGER,
    filename TEXT,
    filepath TEXT,
    FOREIGN KEY(document_id) REFERENCES documents(id)
);

CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT
);
'''

def init_db(db_path=None):
    path = DB_FILE if db_path is None else Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    cur = conn.cursor()
    cur.executescript(SCHEMA)
    conn.commit()
    conn.close()
    return path

if __name__ == "__main__":
    p = init_db()
    print("DB initialized at", p)
