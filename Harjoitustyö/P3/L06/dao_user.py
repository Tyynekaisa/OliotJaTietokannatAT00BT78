from dataclasses import dataclass
from db_conn import DB_CONN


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
            cursor = DB_CONN.cursor()
            cursor.execute(sql, data)
            DB_CONN.commit()
            cursor.close()

        except Exception:
            print("Error while inserting user.")
        return None

    @staticmethod
    def getUsers() -> list[User]:
        users: list[User] = []

        sql = "SELECT id, name, password FROM user"

        try:
            cursor = DB_CONN.cursor()
            cursor.execute(sql)
            records = cursor.fetchall()
            cursor.close()

            for record in records:
                user = User(*record)
                users.append(user)

        except Exception:
            print("Error while fetching users.")

        return users

    @staticmethod
    def getOneUser(name: str) -> User | None:
        sql = "SELECT id, name, password FROM user WHERE name = ?"
        params = (name,)

        user: User | None = None

        try:
            cursor = DB_CONN.cursor()
            cursor.execute(sql, params)
            record = cursor.fetchone()
            cursor.close()

            if record:
                user = User(*record)

        except Exception:
            print("Error while fetching user.")

        return user
