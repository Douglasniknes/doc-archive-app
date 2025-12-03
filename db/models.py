# Minimal ORM-like helpers (sqlite)
import sqlite3
from .db import DB_FILE

def insert_document(doc):
    conn = sqlite3.connect(str(DB_FILE))
    cur = conn.cursor()
    cur.execute("""INSERT INTO documents (protocol_number,date,subject,sender,document_type,comments,archived_folder,source,body)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", (
                   doc.get("protocol_number"),
                   doc.get("date"),
                   doc.get("subject"),
                   doc.get("sender"),
                   doc.get("document_type"),
                   doc.get("comments"),
                   doc.get("archived_folder"),
                   doc.get("source"),
                   doc.get("body"),
    ))
    conn.commit()
    doc_id = cur.lastrowid
    conn.close()
    return doc_id
