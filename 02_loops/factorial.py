# Factorial of a number using a for loop
# Example: 5! = 5 x 4 x 3 x 2 x 1 = 120

n = int(input("Enter a number: "))

fact = 1
for i in range(1, n + 1):
    fact = fact * i

print("Factorial of", n, "is", fact)
