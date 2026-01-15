########################################################
# Task: W8_T3
# Title: Copy utility - Single executable
# Developer: Kaisa Juhola
# Date: 2025-04-29
########################################################
from filehandler import FileHandler
import sys


class Main:
    def __init__(self) -> None:
        # 1. Initialize
        # 2. Operate
        source = sys.argv[1]
        destination = sys.argv[2]
        print(f"Copying {source} to {destination}")
        fileHandle = FileHandler(source, destination)
        fileHandle.copyFile()
        print("Copy operation completed!")
        # 3. Cleanup
        return None


if __name__ == "__main__":
    app = Main()
# type: ignore
