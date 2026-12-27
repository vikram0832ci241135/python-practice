# Practice string slicing: first part, last part, and steps.
# Example: "programming" -> pro, ing, every 2nd letter

text = input("Enter a word: ")

# Slicing uses [start:stop]. Indexing starts from 0.
print("First 3 letters:", text[0:3])
print("Last 3 letters:", text[-3:])
print("From index 2 to end:", text[2:])
# [::2] takes every second character.
print("Every 2nd letter:", text[::2])
# [::-1] reads the string backwards.
print("Reversed by slicing:", text[::-1])
