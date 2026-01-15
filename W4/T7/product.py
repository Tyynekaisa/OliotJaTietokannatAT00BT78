from db_conn import DB_CONN


class Product:

    def __init__(self, manufacturer: str, brand: str, cost: float, price: float) -> None:
        self.manufacturer = manufacturer
        self.brand = brand
        self.cost = cost
        self.price = price
        return None

    @staticmethod
    def createProduct() -> "Product":
        manufacturer = input("- Insert manufacturer: ")
        brand = input("- Insert brand: ")
        cost = float(input("- Insert cost: "))
        price = float(input("- Insert price: "))
        product = Product(manufacturer, brand, cost, price)
        return product

    def insertDB(self) -> None:
        cursor = DB_CONN.cursor()
        cursor.execute("INSERT INTO product (manufacturer, brand, cost, price) VALUES (?, ?, ?, ?);", (self.manufacturer, self.brand, self.cost, self.price))
        DB_CONN.commit()
        cursor.close()
        return None

    @staticmethod
    def queryProducts(products: 'list[Product]' = []) -> 'list[Product]':
        cursor = DB_CONN.cursor()
        producttuples = cursor.execute("SELECT * FROM product").fetchall()
        for row in producttuples:
            manufacturer = row[1]
            brand = row[2]
            cost = row[3]
            price = row[4]
            newproduct = Product(manufacturer, brand, cost, price)
            products.append(newproduct)
        cursor.close()
        return products
