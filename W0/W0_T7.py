########################################################
# Task: W0_T7
# Title: Error handling
# Developer: Kaisa Juhola
# Date: 2024-01-24
########################################################

feed = input("Insert number: ")
try:
    number = float(feed)
    print(f"Inserted value is '{number}'")
except ValueError:
    print("Oops! That wasn't valid number.")
