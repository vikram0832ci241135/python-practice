# Create a tuple and print its items. Example: fruits = ("apple", "banana", "mango")

# A tuple is like a list, but its values cannot be changed
fruits = ("apple", "banana", "mango", "orange")

print("All fruits:", fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
print("Total fruits:", len(fruits))

# Print each fruit one by one using a loop
print("Fruits one by one:")
for fruit in fruits:
    print("-", fruit)
