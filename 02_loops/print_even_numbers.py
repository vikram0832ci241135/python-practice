# Print all even numbers from 1 to n. Example: n = 10 -> 2 4 6 8 10
# An even number gives remainder 0 when divided by 2.

n = int(input("Enter a number: "))

print("Even numbers up to", n, "are:")
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i, end=" ")

print()
