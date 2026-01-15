from dataclasses import dataclass
import sqlite3


@dataclass
class Note:
    id: int
    title: str
    content: str


class NoteDAO:
    @staticmethod
    def addNote(title: str, content: str) -> None:
        sql = "INSERT INTO note (title, content) VALUES (?, ?)"
        data = (title, content)

        try:
            connection = sqlite3.connect('notes.db')
            cursor = connection.cursor()
            cursor.execute(sql, data)
            connection.commit()
            cursor.close()

        except Exception:
            print("Error while inserting note.")

        return None

    @staticmethod
    def getNotes(limit: int = -1) -> list[Note]:
        notes: list[Note] = []

        connection = sqlite3.connect('notes.db')
        cursor = connection.cursor()

        sql = "SELECT id, title, content FROM note"
        # if limit > 0:
        #     sql += f" LIMIT {limit}"

        cursor.execute(sql)
        records = cursor.fetchall()
        cursor.close()

        for record in records:
            note = Note(*record)
            notes.append(note)

        return notes

    @staticmethod
    def getSingleNote(title: str) -> Note | None:

        connection = sqlite3.connect('notes.db')
        cursor = connection.cursor()

        sql = "SELECT id, title, content FROM note WHERE title = ?"
        params = (title,)

        cursor.execute(sql, params)
        record = cursor.fetchone()
        cursor.close()

        note: Note | None = None

        if record:
            note = Note(record[0], record[1], record[2])

        return note

    @staticmethod
    def editNote(note: Note) -> None:
        sql = "UPDATE note SET content = ? WHERE id = ?"
        params = (note.content, note.id)

        connection = sqlite3.connect('notes.db')
        cursor = connection.cursor()
        cursor.execute(sql, params)
        connection.commit()
        cursor.close()

        return None

    @staticmethod
    def deleteNote(title: str) -> int:
        sql = "DELETE FROM note WHERE title = ?"
        params = (title,)

        connection = sqlite3.connect('notes.db')
        cursor = connection.cursor()
        cursor.execute(sql, params)
        connection.commit()
        deletedNotes = cursor.rowcount
        cursor.close()

        return deletedNotes
