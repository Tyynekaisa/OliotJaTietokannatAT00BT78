import hashlib


class User:
    def __init__(self, name: str, password: str):
        self.name = name
        self.password = self._encryptPassword(password)
        return None

    def _encryptPassword(self, textPasswd: str) -> str:
        return hashlib.md5(textPasswd.encode()).hexdigest()

    def checkPassword(self, input: str) -> bool:
        return self.password == hashlib.md5(input.encode()).hexdigest()
