# Print a number triangle pattern using nested loops. Example: rows = 3 prints 1 / 1 2 / 1 2 3
rows = int(input("Enter number of rows: "))

# Outer loop runs once for each row
for i in range(1, rows + 1):
    # Inner loop prints numbers from 1 to the row number
    for j in range(1, i + 1):
        print(j, end=" ")
    # Move to the next line after each row
    print()
