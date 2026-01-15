from db_conn import DB_CONN
from db_conn import DB
from menu_note import MenuNote


class Main:
    def __init__(self) -> None:
        print("Program starting.")
        # 1. initialize
        cursor = DB_CONN.cursor()
        DB.initializeDB()
        # 2. run
        menuNote = MenuNote()
        menuNote.activate()
        # 3. cleanup
        cursor.close()
        DB_CONN.close()
        print("\nProgram ending.")
        return None


if __name__ == "__main__":
    app = Main()
