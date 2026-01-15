########################################################
# Task: W0_T10
# Title: Membership
# Developer: Kaisa Juhola
# Date: 2024-01-24
########################################################

word = input("Insert word: ")
searchTerm = input("Insert search term: ")
index = word.find(searchTerm)
if index == -1:
    print(f"Search term '{searchTerm}' doesn't appears in word '{word}'")
else:
    print(f"Search term '{searchTerm}' do appear in word '{word}'")
