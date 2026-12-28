# Create a list of fruits and print each item with its index.
# Example: fruits = ["apple", "banana", "mango"]

# A list stores many values in one variable, in order.
fruits = ["apple", "banana", "mango", "orange"]

print("Total fruits:", len(fruits))

# range(len(fruits)) gives indexes 0, 1, 2, 3.
for index in range(len(fruits)):
    print(index, "-", fruits[index])

# Indexing starts from 0, so the first item is fruits[0].
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
