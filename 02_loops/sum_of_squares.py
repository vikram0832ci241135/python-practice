# Find the sum of squares of numbers from 1 to n. Example: n = 3 gives 1 + 4 + 9 = 14
n = int(input("Enter a number: "))

total = 0

# Add the square of each number to the total
for i in range(1, n + 1):
    total = total + i * i

print("Sum of squares from 1 to", n, "is", total)
