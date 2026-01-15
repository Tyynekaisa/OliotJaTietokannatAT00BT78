########################################################
# Task: W4_T6
# Title: Query data
# Developer: Kaisa Juhola
# Date: 2025-03-07
########################################################
from db_conn import DB_CONN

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
        # 2. Operate

        while (True):
            print("Options:")
            print("1 - Add product")
            print("2 - Show products")
            print("0 - Exit")

            choice = int(input("Your choice: "))

            if choice == 1:
                print("Insert product details below:")
                manufacturer = input("- Insert manufacturer: ")
                brand = input("- Insert brand: ")
                cost = float(input("- Insert cost: "))
                price = float(input("- Insert price: "))
                print("Adding product...")
                cursor.execute("INSERT INTO product (manufacturer, brand, cost, price) VALUES (?, ?, ?, ?);", (manufacturer, brand, cost, price))
                DB_CONN.commit()
                print("Product added!")
                print()
            elif choice == 2:
                print("No., Manufacturer, Brand, Cost, Price")
                products = cursor.execute("SELECT * FROM product").fetchall()
                x = 1
                for row in products:
                    print(x, row[1], row[2], row[3], row[4], sep=', ')
                    x += 1
                print()
            elif choice == 0:
                break
        # 3. Cleanup
        cursor.close()
        DB_CONN.close()
        print("Program ending.")
        return None


if __name__ == "__main__":
    app = Main()
