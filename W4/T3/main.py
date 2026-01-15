########################################################
# Task: W4_T3
# Title: Establish database connection
# Developer: Kaisa Juhola
# Date: 2025-03-07
########################################################
from db_conn import DB_CONN


class Main:
    def __init__(self) -> None:
        print("Program starting.")
        # 1. Initialize
        # 2. Operate
        # 3. Cleanup
        print("Program ending.")
        DB_CONN.close()
        return None


if __name__ == "__main__":
    app = Main()
