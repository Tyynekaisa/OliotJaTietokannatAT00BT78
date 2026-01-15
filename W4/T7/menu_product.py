from product import Product


class MenuProduct:

    def __init__(self) -> None:
        self.products = []
        return None

    def askChoice(self) -> int:
        choice = -1
        feed = input("Your choice: ")
        if feed.isdigit():
            choice = int(feed)
        return choice

    def showOptions(self) -> None:
        print("Options:")
        print("1 - Add product")
        print("2 - Show products")
        print("0 - Exit")
        return None

    def run(self) -> None:
        choice = -1
        while choice != 0:
            self.showOptions()
            choice = self.askChoice()
            if choice == 1:
                self.addProduct()
            elif choice == 2:
                self.showProducts()
            elif choice == 0:
                pass
            else:
                print("Unknown option, try again.")
        return None

    def addProduct(self) -> None:
        print("Insert product details below:")
        product = Product.createProduct()
        print("Adding product...")
        Product.insertDB(product)
        print("Product added!")
        print()
        return None

    def showProducts(self) -> None:
        print("No., Manufacturer, Brand, Cost, Price")
        products = Product.queryProducts(self.products)
        x = 1
        for row in products:
            print(x, row.manufacturer, row.brand, row.cost, row.price, sep=', ')
            x += 1
        print()
        return None
