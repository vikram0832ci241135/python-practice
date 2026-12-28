# Search for a number in a list and print its position if found.
# Example: list "10 20 30 40", search 30 gives position 3

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
target = int(input("Enter the number to search: "))

found = False

for index in range(len(numbers)):
    if numbers[index] == target:
        # Position for humans starts from 1, index starts from 0.
        print(target, "found at position", index + 1)
        found = True
        break

if not found:
    print(target, "is not in the list")
