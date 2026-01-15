########################################################
# Task: W2_T6
# Title: Deserialize inventory
# Developer: Kaisa Juhola
# Date: 2025-02-12
########################################################

from menu import Menu
from soda_bottle import SodaBottle
from filehandler import FileHandler


class Main:
    def __init__(self) -> None:
        print("Program starting.")
        # 1. Initialize
        print("Loading inventory...")
        inventoryList = FileHandler.readFile()
        bottleList = []
        if len(inventoryList) > 0:
            for item in inventoryList:
                bottle = SodaBottle.deserialize(item)
                bottleList.append(bottle)
        print("Inventory loaded.")
        _menu = Menu(bottleList, inventoryList)
        # 2. Operate
        _menu.run()
        # 3. Cleanup
        print("Program ending.")
        return None


if __name__ == "__main__":
    app = Main()
