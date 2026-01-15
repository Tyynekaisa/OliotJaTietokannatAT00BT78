from dataclasses import dataclass
import sqlite3


@dataclass
class User:
    id: int
    name: str
    password: str


class UserDAO:
    @staticmethod
    def addUser(name: str, password: str) -> None:
        sql = "INSERT INTO user (name, password) VALUES (?, ?)"
        data = (name, password)

        try:
            connection = sqlite3.connect('notes.db')
            cursor = connection.cursor()
            cursor.execute(sql, data)
            connection.commit()
            cursor.close()

        except Exception:
            print("Error while inserting user.")
        return None

    @staticmethod
    def getUsers() -> list[User]:
        users: list[User] = []

        connection = sqlite3.connect('notes.db')
        cursor = connection.cursor()

        sql = "SELECT id, name, password, created_at, updated_at FROM user"

        cursor.execute(sql)
        records = cursor.fetchall()
        cursor.close()

        for record in records:
            user = User(*record)
            users.append(user)

        return users

    @staticmethod
    def getOneUser(name: str) -> User | None:

        connection = sqlite3.connect('notes.db')
        cursor = connection.cursor()

        sql = "SELECT id, name, password FROM user WHERE name = ?"
        params = (name,)

        cursor.execute(sql, params)
        record = cursor.fetchone()
        cursor.close()

        user: User | None = None

        if record:
            user = User(record[0], record[1], record[2])

        return user
