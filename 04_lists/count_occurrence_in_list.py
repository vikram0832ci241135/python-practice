# Count how many times a number appears in a list.
# Example: numbers = [2, 5, 2, 8, 2], search 2 -> appears 3 times

numbers = [2, 5, 2, 8, 2, 5, 9]
print("List:", numbers)

search = int(input("Enter a number to count: "))

count = 0
for number in numbers:
    if number == search:
        count = count + 1

print(search, "appears", count, "times in the list.")
