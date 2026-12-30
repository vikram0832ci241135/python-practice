# Make a new list with the square of every number in a list.
# Example: [1, 2, 3, 4] -> [1, 4, 9, 16]

numbers = [1, 2, 3, 4, 5, 6]
print("Original list:", numbers)

squares = []
for number in numbers:
    squares.append(number * number)

print("Squares list:", squares)

# Show each pair one by one
for i in range(len(numbers)):
    print(numbers[i], "squared is", squares[i])
