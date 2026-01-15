########################################################
# Task: W2_T1
# Title: Serialize
# Developer: Kaisa Juhola
# Date: 2025-02-10
########################################################

from soda_bottle import SodaBottle


class Main:

    def __init__(self) -> None:
        print("Program starting.")
        print("Constructing soda bottle.")
        brand = input("Insert brand: ")
        volume = float(input("Insert volume: "))
        bottle1 = SodaBottle(brand, volume)
        print("SodaBottle object created!")
        print("Serializing SodaBottle object.")
        serialized = bottle1.serialize()
        print("Serialized sodabottle:")
        print(serialized)
        print("Program ending.")
        return None


if __name__ == "__main__":
    app = Main()
