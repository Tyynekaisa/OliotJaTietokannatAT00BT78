########################################################
# Task: W2_T2
# Title: Deserialize from a file
# Developer: Kaisa Juhola
# Date: 2025-02-10
########################################################

from soda_bottle import SodaBottle


class Main:

    def __init__(self) -> None:
        print("Program starting.")
        filename = input("Insert filename: ")
        filehandle = open(filename, 'r', encoding="UTF-8")
        firstrow = filehandle.readline().rstrip("\n")
        filehandle.close()
        print("Deserializing \"" + firstrow + "\"")
        bottle = SodaBottle.deserialize(firstrow)
        print("Looks like " + str(bottle.volume) + " litre " + bottle.brand + " bottle.")
        print("Program ending.")
        return None


if __name__ == "__main__":
    app = Main()
