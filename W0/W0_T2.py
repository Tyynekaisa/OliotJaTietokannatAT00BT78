########################################################
# Task: W0_T2
# Title: Conditional statement
# Developer: Kaisa Juhola
# Date: 2024-01-24
########################################################

print("Per Miller's Law, humans can retain ~7 items in short-term memory.")
strToRemember = input("Insert memorable string: ")
if len(strToRemember) < 7:
    print("This string will be easy to remember.")
else:
    print("This string will be hard to remember.")
