# Use a set to remove duplicates and do union and intersection.
# Example: {1, 2, 2, 3} becomes {1, 2, 3} because a set keeps unique values only

numbers = [10, 20, 10, 30, 20, 40]
unique = set(numbers)
print("Original list:", numbers)
print("Unique values (set):", unique)

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print("Set A:", set_a)
print("Set B:", set_b)
print("Union (all values):", set_a.union(set_b))
print("Intersection (common values):", set_a.intersection(set_b))
print("Difference (only in A):", set_a.difference(set_b))
