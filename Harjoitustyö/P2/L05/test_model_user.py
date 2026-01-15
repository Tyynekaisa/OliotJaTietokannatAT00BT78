from dao_user import UserDAO
from db_conn import DB

DB.initializeDB()

UserDAO.addUser("demo_user", "5c90b96a75d4f9d5a1cfaa6f532afdc8")

users = UserDAO.getUsers()
print(users)

user = UserDAO.getOneUser("demo_user")
print(user)