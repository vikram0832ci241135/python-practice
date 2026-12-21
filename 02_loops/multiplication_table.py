# Multiplication table of a number using a for loop
# Example: number = 7  ->  7 x 1 = 7, 7 x 2 = 14, ... 7 x 10 = 70

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
