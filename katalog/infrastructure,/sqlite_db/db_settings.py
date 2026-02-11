from pathlib import Path
import sqlite3

# db akan dibuat di folder flask_app
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "katalog.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
