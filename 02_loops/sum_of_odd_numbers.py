# Find the sum of odd numbers from 1 to n. Example: n = 10 -> 1+3+5+7+9 = 25
# We add a number to the total only when it is odd.

n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    if i % 2 != 0:
        total = total + i

print("Sum of odd numbers up to", n, "is", total)
