# Merge (join) two lists into one list.
# Example: [1, 2] and [3, 4] merge into [1, 2, 3, 4].

list_one = ["pen", "pencil", "eraser"]
list_two = ["notebook", "scale"]

print("First list:", list_one)
print("Second list:", list_two)

# The + operator joins two lists and makes a new list.
merged = list_one + list_two
print("Merged list:", merged)
print("Total items:", len(merged))

# extend() adds items into the same list instead of making a new one.
list_one.extend(["sharpener"])
print("First list after extend:", list_one)
