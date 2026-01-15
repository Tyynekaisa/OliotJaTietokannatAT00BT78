from dao_user import UserDAO
from menu_note import MenuNote
from model_user import User
import hashlib

CHARACTERS = "abcdefghijklmnopqrstuvwxzABCDEFGHIJKLMNOPQRSTUVWXZ-_"
CHARACTERSPASSWD = "abcdefghijklmnopqrstuvwxzABCDEFGHIJKLMNOPQRSTUVWXZ-_0123456789"


class MenuLogin:
    def __init__(self) -> None:
        return None

    def showOptions(self) -> None:
        print("Options:")
        print("1 - Login")
        print("2 - Register")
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
                self.login()
            elif choice == 2:
                self.register()
            else:
                print("Unknown option.")
            print("")
        return None

    def login(self) -> None:
        print("Insert credentials below:")
        userName = input("Insert username: ")
        passWd = input("Insert password: ")
        user = UserDAO.getOneUser(userName)
        if user:
            if user.password == hashlib.md5(passWd.encode()).hexdigest():
                print("Authenticated!\n")
                menuNote = MenuNote(user)
                menuNote.activate()
            else:
                print("Failed to authenticate!")
        else:
            print("Failed to authenticate!")
        return None

    def register(self) -> None:
        users = UserDAO.getUsers()
        userName = input("Insert username: ")
        if len(userName) < 4:
            print("Username must be minimum of '4' characters long.")
        elif len(userName) > 10:
            print("Username must be maximum of '10' characters long.")
        elif not all(c in CHARACTERS for c in userName):
            print("Username can only contain:")
            print("1. Lower case characters 'a-z'")
            print("2. Upper case characters 'A-Z'")
            print("3. Special characters '_' and '-'")
        elif any(user.name == userName for user in users):
            print("Username already exists!")
        else:
            passWord = input("Insert password: ")
            if len(passWord) < 4:
                print("Password must be minimum of '4' characters long.")
            elif len(passWord) > 10:
                print("Password must be maximum of '10' characters long.")
            elif not all(c in CHARACTERSPASSWD for c in passWord):
                print("Password can only contain:")
                print("1. Lower case characters 'a-z'")
                print("2. Upper case characters 'A-Z'")
                print("3. Special characters '_' and '-'")
            else:
                passWordCheck = input("Insert password again: ")
                if passWord != passWordCheck:
                    print("Passwords do not match!")
                else:
                    newUser = User(userName, passWord)
                    encryptedPassword = newUser.password
                    UserDAO.addUser(userName, encryptedPassword)
                    print("Registration completed!")
        return None
