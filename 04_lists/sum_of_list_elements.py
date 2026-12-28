# Add all numbers in a list entered by the user.
# Example: input "10 20 30" gives sum = 60

# Take numbers separated by spaces, then convert each one to int.
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

total = 0
for number in numbers:
    total = total + number

print("Numbers:", numbers)
print("Sum of all numbers:", total)

# Python also has a built-in sum() function for the same job.
print("Sum using sum():", sum(numbers))
