from dao_user import User


class MenuNote:
    def __init__(self, user: User) -> None:
        self.user = user
        return None

    def showOptions(self, name: str) -> None:
        print(f"User '{name}' options:")
        print("1 - List notes")
        print("2 - View note")
        print("3 - Add note")
        print("4 - Edit note")
        print("5 - Delete note")
        print("0 - Logout")
        return None

    def askChoice(self) -> int:
        choice: int = -1
        feed = input("Your choice: ")
        if feed.isdigit():
            choice = int(feed)
        return choice

    def activate(self) -> None:
        while True:
            self.showOptions(self.user.name)
            choice = self.askChoice()
            if choice == 0:
                break
            elif choice == 1:
                self.listNotes()
            elif choice == 2:
                self.viewNote()
            elif choice == 3:
                self.addNote()
            elif choice == 4:
                self.editNote()
            elif choice == 5:
                self.deleteNote()
            else:
                print("Uknown option.")
            print("")
        return None

    def listNotes(self) -> None:
        print("List notes to be implemented...")
        return None

    def viewNote(self) -> None:
        print("View note to be implemented...")
        return None

    def addNote(self) -> None:
        print("Add note to be implemented...")
        return None

    def editNote(self) -> None:
        print("Edit note to be implemented...")
        return None

    def deleteNote(self) -> None:
        print("Delete note to be implemented...")
        return None
