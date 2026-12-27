# ---- School class Organiser ----

#STEP 1 - CREATE A LIST OF CLASSMATES
classmates = ["Aarav", "Priya", "Rahul", "Sneha", "Dev"]
print("Class list:", classmates)

# STEP 2  ACCESS THE LIST 
print("Total students:", len(classmates))
print("First student:", classmates[0])
print("Last student:", classmates[-1])
print("First three:", classmates[:3])

# STEP 3 - MODIFY THE LIST 
classmates.append("Meera")
print("\nAfter adding Meera:", classmates)

classmates.remove("Dev")
print("After removing Dev:",classmates)

classmates.sort()
print("Sorted alphabetically:", classmates)

classmates.reverse()
print("Reversed:", classmates)

# STEP 4 - CREATE A TEACHER DICTIONARY
teacher = {
    "name": "Mr. Sharma",
    "subject": "Python",
    "experience": 5
}

print("\nTeacher profile:", teacher)

# STEP 5 - DICTIONARY OPERATIONS
print("subject:", teacher["subject"])
print("Experience:", teacher.get("experience", "Not found"))
teacher["experience"] =  6
teacher["email"] = "sharma@school.com"
teacher.pop("experience")
print("Updated teacher profile:", teacher)