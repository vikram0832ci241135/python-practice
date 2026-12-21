

# student = {"name": "Vikram", "age": 21}

# result = student.pop("age")

# print(result)
# print(student)

# student = {"name": "Vikram", "age": 21, "city": "Indore"}

# student.popitem()

# print(student)

# student = {"name": "Vikram", "age": 21}

# student.clear()

# print(student)

# student = {"name": "Vikram", "age": 21}

# new_student = student.copy()

# print(new_student)

# student = {"name": "Vikram"}

# student.setdefault("age", 21)

# print(student)

# student = {"name": "Vikram", "age": 21}

# for key in student:
#     print(key)

# Only values print karna

# for value in student.values():
#     print(value)

# print(student.get("city", "Not Found"))


student = {
    "name": "Vikram",
    "age": 21,
    "branch": "CSIT",
    "marks": 85
}

# Display all student details
print("Student Details:")
for key, value in student.items():
    print(key, ":", value)

# Display all keys
print("\nAll Keys:")
print(student.keys())

# Display all values
print("\nAll Values:")
print(student.values())

# Access value using get()
print("\nStudent Name:", student.get("name"))

# Add new data using setdefault()
student.setdefault("city", "Indore")

# Update existing data
student.update({"marks": 92, "age": 22})

print("\nUpdated Student Details:")
print(student)
