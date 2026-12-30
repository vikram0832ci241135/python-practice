# Remove duplicate values from a list, keeping the first copy.
# Example: [1, 2, 2, 3, 1] -> [1, 2, 3]

numbers = [10, 20, 10, 30, 20, 40, 30]
print("Original list:", numbers)

unique_numbers = []
for number in numbers:
    # Add the number only if it is not already in the new list
    if number not in unique_numbers:
        unique_numbers.append(number)

print("List without duplicates:", unique_numbers)
