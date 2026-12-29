# Reverse a list using a loop. Example: [1, 2, 3] becomes [3, 2, 1].
# We walk from the last index down to 0 and build a new list.

numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

reversed_numbers = []
# range(start, stop, step): start at last index, go down by 1.
for index in range(len(numbers) - 1, -1, -1):
    reversed_numbers.append(numbers[index])

print("Reversed list:", reversed_numbers)

# Python also has a shortcut: numbers[::-1] gives the same result.
print("Shortcut result:", numbers[::-1])
