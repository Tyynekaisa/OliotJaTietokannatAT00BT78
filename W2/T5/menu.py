from soda_bottle import SodaBottle


class Menu:

    def __init__(self) -> None:
        self.bottles = []
        self.bottlestrings = []
        return None

    def add_bottle(self) -> None:
        print("Creating soda bottle.")
        brand = input("Insert brand: ")
        volume = float(input("Insert volume: "))
        bottle = SodaBottle(brand, volume)
        self.bottles.append(bottle)
        bottlestring = bottle.serialize() + "\n"
        self.bottlestrings.append(bottlestring)
        return None

    def show_bottle(self) -> None:
        print("#### Soda bottles ####")
        for i in range(len(self.bottles)):
            print("Bottle " + str(i+1) + ":")
            print(self.bottles[i])
        print("#### Soda bottles ####")
        return None

    def save_bottle(self) -> None:
        print("Saving soda bottles...")
        filehandle = open("inventory.txt", 'w', encoding="UTF-8")
        for row in self.bottlestrings:
            filehandle.write(row)
        filehandle.close()
        print("Saving completed!")
        return None

    def askChoice(self) -> int:
        choice = -1
        feed = input("Your choice: ")
        if feed.isdigit():
            choice = int(feed)
        return choice

    def run(self) -> None:
        choice = -1
        while choice != 0:
            print("Menu:")
            print("1 - Add bottle")
            print("2 - Show bottles")
            print("3 - Save bottle")
            print("0 - Exit")
            choice = self.askChoice()
            if choice == 1:
                self.add_bottle()
            elif choice == 2:
                self.show_bottle()
            elif choice == 3:
                self.save_bottle()
            elif choice == 0:
                pass
            else:
                print("Unknown option, try again.")
            print("")
        print("Exiting program.")
        return None
