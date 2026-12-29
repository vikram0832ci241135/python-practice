# Add and remove items in a list. Example: add "mango", remove "banana".
# append() adds an item at the end, remove() deletes a named item.

fruits = ["apple", "banana", "orange"]
print("Starting list:", fruits)

new_fruit = input("Enter a fruit to add: ")
fruits.append(new_fruit)
print("After adding:", fruits)

remove_fruit = input("Enter a fruit to remove: ")
if remove_fruit in fruits:
    fruits.remove(remove_fruit)
    print("After removing:", fruits)
else:
    print(remove_fruit, "is not in the list.")

print("Total fruits now:", len(fruits))
