# Extract only the digits from a string.
# Example: input "abc123xy45" gives digits "12345".

text = input("Enter a string: ")

digits = ""
for ch in text:
    if ch.isdigit():
        digits += ch

if digits:
    print("Digits found:", digits)
else:
    print("No digits found in the string.")
