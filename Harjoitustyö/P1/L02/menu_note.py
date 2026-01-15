from kirje import Kirje, KirjeDetails

# TEMPORARY START
from model_note import Note
NOTES = [
    Note(1, "example", "Hello\nworld"),
    Note(2, "tomorrow", "eat\nplay\nsleep")
]
# TEMPORARY END


class MenuNote:
    def __init__(self) -> None:
        return None

    def showOptions(self) -> None:
        print("Options:")
        print("1 - List notes")
        print("2 - View note")
        print("3 - Add note")
        print("4 - Edit note")
        print("5 - Delete note")
        print("0 - Exit")
        return None

    def askChoice(self) -> int:
        choice: int = -1
        feed = input("Your choice: ")
        if feed.isdigit():
            choice = int(feed)
        return choice

    def activate(self) -> None:
        while True:
            self.showOptions()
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
        if len(NOTES) == 0:
            print("There are no notes to display.")
        else:
            rows: list[str] = []  # Apulista
            for note in NOTES:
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
            memo_list.display("default")

            rows.clear()

        return None

    def viewNote(self) -> None:
        title = input("Search note by title: ")
        foundNote: bool = False

        for note in NOTES:
            if note.title == title:
                foundNote = True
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
                break

        if foundNote is False:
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

        memo = Note(len(NOTES) + 1, title, content)
        NOTES.append(memo)
        rows.clear()
        print("Note stored!")

        return None

    def editNote(self) -> None:
        title = input("Insert note title: ")
        foundNote = False

        for note in NOTES:
            if note.title == title:
                foundNote = True
                rows = note.content.split('\n')
                rowNumber = int(input(f"Insert row number to edit 1-{len(rows)}, 0 to cancel: ")) - 1
                if rowNumber == -1:
                    print("Cancelled")
                    break
                else:
                    replacementRow = input("Insert replacement row: ")
                    rows[rowNumber] = replacementRow
                    note.content = '\n'.join(rows)
                    print("Edit completed!")
                    rows.clear()

        if foundNote is False:
            print(f"'{title}' not found.")

        return None

    def deleteNote(self) -> None:
        title = input("Delete note (insert title): ")
        foundNote: bool = False

        i = 0
        for note in NOTES:
            if note.title == title:
                foundNote = True
                del NOTES[i]
                print("Note deleted.")
                break
            i += 1

        if foundNote is False:
            print("Not found.")

        return None
