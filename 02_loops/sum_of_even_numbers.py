# Sum of even numbers from 1 to N using a for loop and if
# Example: N = 10 -> 2 + 4 + 6 + 8 + 10 = 30

n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        total = total + i

print("Sum of even numbers up to", n, "is", total)
