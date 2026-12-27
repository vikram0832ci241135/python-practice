# Find the longest word in a sentence.
# Example: "I love Python programming" -> programming

sentence = input("Enter a sentence: ")

# split() breaks the sentence into a list of words.
words = sentence.split()

longest = ""
for word in words:
    # Keep the word if it is longer than the one saved so far.
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)
print("Length:", len(longest))
