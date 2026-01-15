########################################################
# Task: W4_T6
# Title: Query data
# Developer: Kaisa Juhola
# Date: 2025-03-07
########################################################
from db_conn import DB_CONN
from menu_product import MenuProduct

# Constants
PRODUCT_TABLE_STATEMENT = """
CREATE TABLE IF NOT EXISTS product(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    manufacturer VARCHAR(255) NOT NULL,
    brand VARCHAR(255) NOT NULL,
    cost REAL NOT NULL,
    price REAL NOT NULL
);
"""


class Main:
    def __init__(self) -> None:
        print("Program starting.")
        # 1. Initialize
        cursor = DB_CONN.cursor()
        cursor.execute(PRODUCT_TABLE_STATEMENT)
        DB_CONN.commit()
        _menu = MenuProduct()
        # 2. Operate
        _menu.run()
        # 3. Cleanup
        cursor.close()
        DB_CONN.close()
        print("Program ending.")
        return None


if __name__ == "__main__":
    app = Main()
