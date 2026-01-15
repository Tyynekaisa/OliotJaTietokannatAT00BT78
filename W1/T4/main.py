from coin_acceptor import CoinAcceptor


class Main:

    def __init__(self) -> None:
        coins = CoinAcceptor(0)

        while (True):
            print("1 - Insert coin")
            print("2 - Show coins")
            print("3 - Return coins")
            print("0 - Exit program")

            choice = int(input("Your choice: "))

            if choice == 1:
                coins.insertCoin()
                print()
            elif choice == 2:
                coinAmount = coins.getAmount()
                print(f"Currently '{coinAmount}' coins in coin acceptor")
                print()
            elif choice == 3:
                returnedCoins = coins.returnCoins()
                print(f"Coin acceptor returned '{returnedCoins}' coins.")
                print()
            elif choice == 0:
                break

        return None


if __name__ == "__main__":
    print("Program starting.")
    app = Main()
    print("Program ending.")
