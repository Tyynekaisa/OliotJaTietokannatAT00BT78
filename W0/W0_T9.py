########################################################
# Task: W0_T9
# Title: Read file
# Developer: Kaisa Juhola
# Date: 2024-01-24
########################################################

fileName = input("Insert filename to read: ")
try:
    filehandle = open(fileName, "r", encoding="utf-8")
    rows = filehandle.readlines()
    content = "".join(rows)
    filehandle.close()
    print(f"#### {fileName} content ####")
    print(content)
    print(f"#### {fileName} content ####")
except FileNotFoundError:
    print(f"File '{fileName}' not found.")
