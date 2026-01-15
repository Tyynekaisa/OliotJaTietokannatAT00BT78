import sqlite3
from pathlib import Path

DB_FILEPATH = Path("./dev.db").resolve()
DB_CONN = sqlite3.connect(DB_FILEPATH)
