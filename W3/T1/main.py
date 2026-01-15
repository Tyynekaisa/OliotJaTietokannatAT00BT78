########################################################
# Task: W3_T1
# Title: Python
# Developer: Kaisa Juhola
# Date: 2025-02-12
########################################################

from person import Person


class Main:
    def __init__(self) -> None:
        print("Program starting.")
        # 1. Initialize
        print("Creating person...")
        person = Person("John", "Doe", 30)
        print("Person created.")
        # 2. Operate
        print("Name: " + person.getFullname())
        print("Age: " + str(person.getAge()))
        print("Person has now birthday...")
        person.ageUp()
        print("New age: " + str(person.getAge()))
        # 3. Cleanup
        print("Program ending.")
        return None


if __name__ == "__main__":
    app = Main()
