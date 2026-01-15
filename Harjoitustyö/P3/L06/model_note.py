from dataclasses import dataclass
from db_conn import DB_CONN


@dataclass
class Note:
    id: int
    title: str
    content: str
    user_id: int


class NoteDAO:
    @staticmethod
    def addNote(title: str, content: str, user_id: int) -> None:
        sql = "INSERT INTO note (title, content, user_id) VALUES (?, ?, ?)"
        data = (title, content, user_id)

        try:
            cursor = DB_CONN.cursor()
            cursor.execute(sql, data)
            DB_CONN.commit()
            cursor.close()

        except Exception:
            print("Error while inserting note.")

        return None

    @staticmethod
    def getNotes(user_id: int, limit: int = -1) -> list[Note]:
        notes: list[Note] = []

        cursor = DB_CONN.cursor()

        sql = "SELECT id, title, content, user_id FROM note WHERE user_id = ?"
        params = (user_id,)
        # if limit > 0:
        #     sql += f" LIMIT {limit}"

        cursor.execute(sql, params)
        records = cursor.fetchall()
        cursor.close()

        for record in records:
            note = Note(*record)
            notes.append(note)

        return notes

    @staticmethod
    def getSingleNote(title: str, user_id: int) -> Note | None:

        cursor = DB_CONN.cursor()

        sql = "SELECT id, title, content, user_id FROM note WHERE title = ? AND user_id = ?"
        params = (title, user_id)

        cursor.execute(sql, params)
        record = cursor.fetchone()
        cursor.close()

        note: Note | None = None

        if record:
            note = Note(*record)

        return note

    @staticmethod
    def editNote(note: Note) -> None:
        sql = "UPDATE note SET content = ? WHERE id = ?"
        params = (note.content, note.id)

        cursor = DB_CONN.cursor()
        cursor.execute(sql, params)
        DB_CONN.commit()
        cursor.close()

        return None

    @staticmethod
    def deleteNote(title: str, user_id: int) -> int:
        sql = "DELETE FROM note WHERE title = ? AND user_id = ?"
        params = (title,user_id)

        cursor = DB_CONN.cursor()
        cursor.execute(sql, params)
        DB_CONN.commit()
        deletedNotes = cursor.rowcount
        cursor.close()

        return deletedNotes
