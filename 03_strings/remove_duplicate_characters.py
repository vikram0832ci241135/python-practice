# Remove duplicate characters from a string, keeping the order.
# Example: "banana" -> ban

text = input("Enter a string: ")

result = ""
for char in text:
    # Add the character only if it is not already in result.
    if char not in result:
        result = result + char

print("Original:", text)
print("Without duplicates:", result)
