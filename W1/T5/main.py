from coin_acceptor import CoinAcceptor


class Main:

    def __init__(self) -> None:
        print("Welcome to coin acceptor program.")
        print("Insert new coin by typing it's value (0 returns the money, -1 exits the program)")
        coins = CoinAcceptor(0, 0)

        while (True):
            print()
            value = input("Insert coin(0 return, -1 exit): ")

            if value == "-1":
                print("Exiting program.")
                print()
                break
            elif value == "0":
                print("Returning coins...")
                returned = coins.returnCoins()
                returnedAmount = returned[0]
                returnedValue = returned[1]
                print(f"{returnedAmount} coins with {returnedValue}€ value returned.")
            else:
                print("Inserting...")
                value = float(value)
                coins.insertCoin(value)
            print(f"Inserted coins - {coins.getAmount()}, value - {coins.getValue()}€")

        return None


if __name__ == "__main__":
    print("Program starting.")
    app = Main()
    print("Program ending.")
