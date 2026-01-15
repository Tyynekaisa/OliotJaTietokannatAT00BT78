class Menu:

    def add_bottle(self) -> None:
        print("'Add bottle' not implemented yet.")
        return None

    def show_bottle(self) -> None:
        print("'Show bottle' not implemented yet.")
        return None

    def save_bottle(self) -> None:
        print("'Save bottle' not implemented yet.")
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
            print("2 - Show bottle")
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
