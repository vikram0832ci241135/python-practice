# Split a sentence into words, then join them with hyphens.
# Example: "learn python daily" -> learn-python-daily

sentence = input("Enter a sentence: ")

# split() gives a list of words.
words = sentence.split()
print("Words:", words)
print("Total words:", len(words))

# join() connects the words using "-" between them.
joined = "-".join(words)
print("Joined with hyphens:", joined)
