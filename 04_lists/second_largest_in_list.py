# Find the second largest number in a list.
# Example: [12, 45, 7, 45, 30] -> second largest is 30

numbers = [12, 45, 7, 45, 30, 18]
print("List:", numbers)

largest = max(numbers)

second_largest = None
for number in numbers:
    if number != largest:
        if second_largest is None or number > second_largest:
            second_largest = number

print("Largest number:", largest)
print("Second largest number:", second_largest)
