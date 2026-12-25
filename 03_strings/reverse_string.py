# Reverse a string using a loop. Example: "python" -> "nohtyp"
# Take a word from the user
text = input("Enter a word: ")

# Start with an empty string to build the answer
reversed_text = ""

# Loop through each character one by one
for ch in text:
    # Put current character at the front
    reversed_text = ch + reversed_text

print("Original:", text)
print("Reversed:", reversed_text)
