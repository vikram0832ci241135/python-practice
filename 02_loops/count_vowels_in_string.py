# Count the vowels (a, e, i, o, u) in a word using a loop. Example: "python" has 1 vowel
word = input("Enter a word: ")

count = 0

# Check each letter of the word one by one
for letter in word.lower():
    if letter in "aeiou":
        count = count + 1

print("Number of vowels in", word, "is", count)
