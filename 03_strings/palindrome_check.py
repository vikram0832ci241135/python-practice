# Check if a word is a palindrome (same forwards and backwards). Example: "madam" -> palindrome
# Take a word from the user and make it small letters
word = input("Enter a word: ").lower()

# Reverse the word using slicing [::-1]
reversed_word = word[::-1]

print("Reversed word:", reversed_word)

# If both are same, it is a palindrome
if word == reversed_word:
    print(word, "is a palindrome")
else:
    print(word, "is not a palindrome")
