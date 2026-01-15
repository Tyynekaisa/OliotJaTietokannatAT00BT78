########################################################
# Task: W8_T1
# Title: Copy utility - User inputs
# Developer: Kaisa Juhola
# Date: 2025-04-29
########################################################
from filehandler import FileHandler


class Main:
    def __init__(self) -> None:
        # 1. Initialize
        # 2. Operate
        print("Welcome to the copy utility.")
        source = input("Insert source filepath: ")
        destination = input("Insert destination filepath: ")
        fileHandle = FileHandler(source, destination)
        fileHandle.copyFile()
        print("Copy operation completed!")
        # 3. Cleanup
        return None


if __name__ == "__main__":
    app = Main()
