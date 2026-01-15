########################################################
# Task: W8_T8
# Title: Ceasar Cipher - ROT18
# Developer: Kaisa Juhola
# Date: 2025-04-29
########################################################
import sys

LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIGITS = "0123456789"


class Main:
    def __init__(self) -> None:
        # 1. Initialize
        # 2. Operate
        text = ' '.join(sys.argv[1:])
        CipheredWord = ""
        for char in text:
            if char in LOWER_ALPHABETS:
                CipheredWord += LOWER_ALPHABETS[(LOWER_ALPHABETS.index(char) + 13) % 26]
            elif char in UPPER_ALPHABETS:
                CipheredWord += UPPER_ALPHABETS[(UPPER_ALPHABETS.index(char) + 13) % 26]
            elif char in DIGITS:
                CipheredWord += DIGITS[(DIGITS.index(char) + 5) % 10]
            else:
                CipheredWord += char
        print(CipheredWord)
        # 3. Cleanup
        return None


if __name__ == "__main__":
    app = Main()
