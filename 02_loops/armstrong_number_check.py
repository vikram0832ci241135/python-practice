# Check if a 3-digit number is an Armstrong number. Example: 153 is Armstrong because 1^3 + 5^3 + 3^3 = 153
num = int(input("Enter a 3-digit number: "))

temp = num
total = 0

# Take each digit and add its cube to the total
while temp > 0:
    digit = temp % 10
    total = total + digit * digit * digit
    temp = temp // 10

if total == num:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
