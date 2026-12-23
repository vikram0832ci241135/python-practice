# Print all odd numbers from 1 to n. Example: n = 10 -> 1 3 5 7 9
# An odd number gives remainder 1 when divided by 2.

n = int(input("Enter a number: "))

print("Odd numbers up to", n, "are:")
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i, end=" ")

print()
