# Count how many times each word appears in a sentence using a dictionary.
# Example: "python is easy python is fun" -> python: 2, is: 2, easy: 1, fun: 1

sentence = input("Enter a sentence: ")
words = sentence.lower().split()

count = {}
for word in words:
    if word in count:
        count[word] = count[word] + 1
    else:
        count[word] = 1

print("Word counts:")
for word, times in count.items():
    print(word, ":", times)
