# Insert an item at a position and pop (remove) an item from a list.
# Example: fruits = ["apple", "banana"], insert "mango" at index 1
#          -> ["apple", "mango", "banana"]

fruits = ["apple", "banana", "orange"]
print("Start:", fruits)

new_fruit = input("Enter a fruit to insert in the middle: ")
# insert(index, value) adds the value at that position
fruits.insert(1, new_fruit)
print("After insert:", fruits)

# pop() removes and returns the last item
removed = fruits.pop()
print("Popped item:", removed)
print("Final list:", fruits)
