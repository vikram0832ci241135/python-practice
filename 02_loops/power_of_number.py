# Find base raised to the power using a loop. Example: base = 2, power = 4 gives 16
base = int(input("Enter the base number: "))
power = int(input("Enter the power: "))

result = 1

# Multiply the base by itself 'power' times
for i in range(power):
    result = result * base

print(base, "raised to the power", power, "is", result)
