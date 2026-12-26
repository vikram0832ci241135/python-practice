# Count uppercase and lowercase letters in a string.
# Example: input "Hello World" gives uppercase = 2, lowercase = 8.

text = input("Enter a string: ")

uppercase = 0
lowercase = 0

for ch in text:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1

print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
