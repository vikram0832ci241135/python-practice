# Count the number of digits in a number using a while loop
# Example: 12345 -> 5 digits

n = int(input("Enter a number: "))
count = 0

while n > 0:
    count = count + 1
    n = n // 10

print("Number of digits is", count)
