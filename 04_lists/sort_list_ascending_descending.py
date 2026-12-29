# Sort a list in ascending and descending order.
# Example: [40, 10, 30] sorted ascending is [10, 30, 40].

marks = [72, 45, 90, 60, 85]
print("Original marks:", marks)

# sorted() makes a new sorted list; the original stays unchanged.
ascending = sorted(marks)
print("Ascending order:", ascending)

# reverse=True gives biggest number first.
descending = sorted(marks, reverse=True)
print("Descending order:", descending)

print("Highest mark:", descending[0])
print("Lowest mark:", ascending[0])
