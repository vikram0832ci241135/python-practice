# Sum of digits of a number using a while loop
# Example: 1234 -> 1 + 2 + 3 + 4 = 10

n = int(input("Enter a number: "))
total = 0

while n > 0:
    digit = n % 10
    total = total + digit
    n = n // 10

print("Sum of digits is", total)
