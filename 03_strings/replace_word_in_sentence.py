# Replace one word in a sentence with another word.
# Example: "I like Java", replace "Java" with "Python"
# gives "I like Python".

sentence = input("Enter a sentence: ")
old_word = input("Word to replace: ")
new_word = input("New word: ")

if old_word in sentence:
    updated = sentence.replace(old_word, new_word)
    print("Updated sentence:", updated)
else:
    print("Word not found in the sentence.")
