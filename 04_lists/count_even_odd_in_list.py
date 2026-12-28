# Count how many even and odd numbers are in a list.
# Example: input "1 2 3 4 5" gives even = 2, odd = 3

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

even_count = 0
odd_count = 0

for number in numbers:
    # A number divisible by 2 with remainder 0 is even.
    if number % 2 == 0:
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1

print("Numbers:", numbers)
print("Even numbers:", even_count)
print("Odd numbers:", odd_count)
