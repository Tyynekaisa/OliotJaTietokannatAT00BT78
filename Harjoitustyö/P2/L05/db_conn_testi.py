from pathlib import Path
import sqlite3
import sys

DB_FILEPATH = Path().joinpath("./notes.db")
DB_CONN = sqlite3.connect(DB_FILEPATH)


class DB:
    def __init__(self) -> None:
        return None

    @staticmethod
    def loadSqlScript(filepath: str) -> str:
        content = ""
        try:
            with open(filepath, "r", encoding='utf-8') as fileHandle:
                content = fileHandle.read()
        except FileNotFoundError:
            print(f"Error: File '{filepath}' not found.")
            sys.exit(-1)
        except Exception as e:
            print(f"Error: Failed to read '{filepath}' file. Details: {e}")
            sys.exit(-1)
        return content

    @staticmethod
    def initializeDB() -> None:
        script = DB.loadSqlScript("setup.sql")
        cursor = DB_CONN.cursor()
        cursor.executescript(script)
        DB_CONN.commit()
        cursor.close()
        return None
