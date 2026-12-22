# Reverse a number using a while loop
# Example: 1234 -> 4321

n = int(input("Enter a number: "))
rev = 0

while n > 0:
    digit = n % 10          # last digit nikalo
    rev = rev * 10 + digit  # reverse me jodo
    n = n // 10             # last digit hatao

print("Reversed number is", rev)
