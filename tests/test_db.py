import os
from db.db import init_db, DB_FILE

def test_init_db(tmp_path):
    p = tmp_path / "test.db"
    init_db(db_path=str(p))
    assert p.exists()
