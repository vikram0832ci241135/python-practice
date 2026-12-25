# Find length of a string and print it in upper and lower case. Example: "Vikram" -> length 6
# Take a word or name from the user
text = input("Enter a word: ")

# len() counts total characters in the string
length = len(text)

# upper() makes all letters capital, lower() makes all small
print("Length:", length)
print("Upper case:", text.upper())
print("Lower case:", text.lower())

# First and last character using indexing
# Index starts from 0, and -1 means the last character
if length > 0:
    print("First character:", text[0])
    print("Last character:", text[-1])
