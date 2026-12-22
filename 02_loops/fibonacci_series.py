# Fibonacci series using a for loop
# Example: first 7 terms -> 0 1 1 2 3 5 8

terms = int(input("How many terms? "))
a, b = 0, 1

for i in range(terms):
    print(a, end=" ")
    a, b = b, a + b

print()
