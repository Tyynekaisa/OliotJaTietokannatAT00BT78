from kirje import Kirje, KirjeDetails
from model_note import NoteDAO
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
        notes = NoteDAO.getNotes(self.user.id)
        if len(notes) == 0:
            print("There are no notes.")
        else:
            rows: list[str] = []  # Apulista
            for note in notes:
                rows.append(f"{note.id} - {note.title}")
            content = '\n'.join(rows)

            memo_list_details = KirjeDetails(
                content=content,
                header_separation=" - ",
                headers={
                    'ID': 'Title',
                    'Title': ' notes '
                }
            )

            memo_list = Kirje(memo_list_details)
            memo_list.display("streamlined")

            rows.clear()

        return None

    def viewNote(self) -> None:
        title = input("Search note by title: ")

        note = NoteDAO.getSingleNote(title, self.user.id)
        if note:
            memo_details = KirjeDetails(
                content=note.content,
                header_separation=" - ",
                headers={
                    'ID': note.id,
                    'Title': note.title
                    }
                )
            current_memo = Kirje(memo_details)
            current_memo.display("default")

        else:
            print("Not found.")

        return None

    def addNote(self) -> None:
        title = input("Insert title: ")
        amount = int(input("Insert the amount of rows: "))
        rows: list[str] = []
        i = 0
        for i in range(amount):
            row = input(f"Insert row {i + 1}: ")
            rows.append(row)
            i += 1
        content = '\n'.join(rows)

        NoteDAO.addNote(title, content, self.user.id)
        rows.clear()
        print("Note stored!")

        return None

    def editNote(self) -> None:
        title = input("Insert note title: ")

        note = NoteDAO.getSingleNote(title, self.user.id)
        if note:
            rows = note.content.split('\n')
            rowNumber = int(input(f"Insert row number to edit 1-{len(rows)}, 0 to cancel: "))
            if rowNumber == 0:
                print("Cancelled.")
            else:
                replacementRow = input("Insert replacement row: ")
                rows[rowNumber-1] = replacementRow
                note.content = '\n'.join(rows)
                NoteDAO.editNote(note)
                print("Edit completed!")
                rows.clear()
        else:
            print(f"'{title}' not found.")

        return None

    def deleteNote(self) -> None:
        title = input("Delete note (insert title): ")
        deleted = NoteDAO.deleteNote(title, self.user.id)

        if deleted == 1:
            print("Note deleted.")
        else:
            print(f"'{title}' not found.")

        return None
