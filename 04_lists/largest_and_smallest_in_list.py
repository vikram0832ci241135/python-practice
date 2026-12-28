# Find the largest and smallest number in a list.
# Example: input "4 9 2 7" gives largest = 9, smallest = 2

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

# Start by assuming the first number is both largest and smallest.
largest = numbers[0]
smallest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number
    if number < smallest:
        smallest = number

print("Numbers:", numbers)
print("Largest number:", largest)
print("Smallest number:", smallest)
