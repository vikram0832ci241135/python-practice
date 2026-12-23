# Print a right triangle star pattern. Example: rows = 4
# *
# **
# ***
# ****
# The outer loop controls rows, the inner loop prints stars in a row.

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()
