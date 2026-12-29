# Find the average of numbers in a list.
# Example: average of [10, 20, 30] is 20.0.

# Ask how many numbers the user wants to enter.
count = int(input("How many numbers? "))

numbers = []
for i in range(count):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

print("Your numbers:", numbers)

total = sum(numbers)
average = total / len(numbers)

print("Sum:", total)
print("Average:", average)
