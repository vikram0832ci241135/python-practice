# Count how many times a character appears in a string. Example: "banana", 'a' -> 3
# Take the main text and the character to search
text = input("Enter text: ").lower()
ch = input("Enter character to count: ").lower()

# Start counting from zero
count = 0

# Check every character in the text
for letter in text:
    if letter == ch:
        count = count + 1

print("Character", ch, "appears", count, "times")
# Python also has a ready-made count() method
print("Using count() method:", text.count(ch))
