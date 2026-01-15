from db_conn import DB_CONN
from db_conn import DB
from menu_login import MenuLogin
from dao_user import UserDAO


class Main:
    def __init__(self) -> None:
        print("Program starting.")
        # 1. initialize
        cursor = DB_CONN.cursor()
        DB.initializeDB()
        demoUser = UserDAO.getOneUser("demo_user")
        if demoUser is None:
            UserDAO.addUser("demo_user", "5c90b96a75d4f9d5a1cfaa6f532afdc8")
        # 2. run
        menuLogin = MenuLogin()
        menuLogin.activate()
        # 3. cleanup
        cursor.close()
        DB_CONN.close()
        print("\nProgram ending.")
        return None


if __name__ == "__main__":
    app = Main()
