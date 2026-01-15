class Person:
    first_name: str
    last_name: str

    def __init__(self, fname: str, lname: str) -> None:
        self.first_name = fname
        self.last_name = lname
        return None

    def fullname(self) -> None:
        fullname = self.first_name + " " + self.last_name
        print(fullname)
        return None
