########################################################
# Task: W0_T5
# Title: While-loop
# Developer: Kaisa Juhola
# Date: 2024-01-24
########################################################

value = 0.0
while True:
    print("Current value", value)
    feed = input("Add number(empty stops): ")
    if feed == "":
        break
    else:
        number = float(feed)
        value += number

print("Final value", value)
