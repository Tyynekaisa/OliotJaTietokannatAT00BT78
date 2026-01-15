from pathlib import Path
import sqlite3

DB_FILEPATH = Path().joinpath("./notes.db")
DB_CONN = sqlite3.connect(DB_FILEPATH)
