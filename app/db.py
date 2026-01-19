import sqlite3
from pathlib import Path
import sys

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
DB_PATH = BASE_DIR / "cripto_ir.db"

def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS operacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ativo TEXT,
            quantidade REAL,
            preco REAL,
            tipo TEXT,
            data TEXT
        )
    """)
    conn.commit()
    conn.close()
