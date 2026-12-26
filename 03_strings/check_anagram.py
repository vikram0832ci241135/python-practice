# Check whether two strings are anagrams of each other.
# Anagrams use the same letters in a different order.
# Example: "listen" and "silent" are anagrams.

first = input("Enter first word: ").lower()
second = input("Enter second word: ").lower()

# sorted() puts the letters in order, so anagrams match.
if sorted(first) == sorted(second):
    print("Yes, they are anagrams.")
else:
    print("No, they are not anagrams.")
