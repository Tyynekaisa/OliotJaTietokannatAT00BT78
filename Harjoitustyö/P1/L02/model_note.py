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

        except Exception as e:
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
