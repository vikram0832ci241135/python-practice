# Check if a small word is present inside a sentence.
# Example: sentence "Python is fun", word "fun" -> found

sentence = input("Enter a sentence: ")
word = input("Enter a word to search: ")

# The "in" operator checks if word is inside sentence.
if word in sentence:
    print(word, "is present in the sentence.")
    # find() gives the starting index of the word.
    print("It starts at index:", sentence.find(word))
else:
    print(word, "is not present in the sentence.")
