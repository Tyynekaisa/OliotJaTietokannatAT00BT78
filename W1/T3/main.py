from counter import Counter


class Main:

    def __init__(self) -> None:
        print("Initializing counter...")
        counter = Counter(0)
        print("Counter initialized.")

        while (True):
            print("")
            print("Options:")
            print("1) Add count")
            print("2) Get count")
            print("3) Zero count")
            print("0) Exit program")

            choice = int(input("Choice: "))

            if choice == 1:
                counter.addCount()
                print("Count increased")
            elif choice == 2:
                count = counter.getCount()
                print(f"Current count '{count}'")
            elif choice == 3:
                counter.zeroCount()
                print("Count zeroed")
            elif choice == 0:
                print()
                break

        return None


if __name__ == "__main__":
    print("Program starting.")
    app = Main()
    print("Program ending.")
