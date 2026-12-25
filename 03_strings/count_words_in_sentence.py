# Count words in a sentence. Example: "I love python" -> 3 words
# Take a full sentence from the user
sentence = input("Enter a sentence: ")

# split() breaks sentence into a list of words by spaces
words = sentence.split()

print("Words:", words)
print("Total words:", len(words))

# Print each word with its number
for i in range(len(words)):
    print(i + 1, "-", words[i])
