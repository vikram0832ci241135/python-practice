# Sum of first N natural numbers using a for loop
# Example: N = 5  ->  1 + 2 + 3 + 4 + 5 = 15

n = int(input("Enter a number: "))

total = 0
for i in range(1, n + 1):
    total = total + i

print("Sum of first", n, "numbers is", total)
