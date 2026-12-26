# Remove all spaces from a string.
# Example: input "I love Python" gives "IlovePython".

text = input("Enter a string: ")

result = ""
for ch in text:
    if ch != " ":
        result += ch

print("Original string:", text)
print("Without spaces:", result)
