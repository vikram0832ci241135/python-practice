# Count how many times a value appears in a tuple and find its position.
# Example: numbers = (10, 20, 10, 30) -> 10 appears 2 times, first position is 0

numbers = (10, 20, 10, 30, 10, 40, 20)
print("Tuple:", numbers)

value = int(input("Enter a number to search: "))

if value in numbers:
    print(value, "appears", numbers.count(value), "times")
    print("First position of", value, "is", numbers.index(value))
else:
    print(value, "is not in the tuple")
