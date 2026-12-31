# Create a dictionary for a student and print details.
# Example: student = {"name": "Vikram", "age": 20, "course": "CSIT"}

# A dictionary stores data as key and value pairs
student = {
    "name": "Vikram",
    "age": 20,
    "course": "CSIT",
    "city": "Indore",
}

print("Student details:", student)
print("Name:", student["name"])
print("Course:", student["course"])

# Add a new key and update an old value
student["college"] = "Chameli Devi Group of Institutions"
student["age"] = 21
print("Updated details:", student)
