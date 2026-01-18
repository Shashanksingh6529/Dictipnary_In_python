student = {
    "name": "Mogali",
    "age": 21,
    "course": "Data Science"
}

print(student)

student["age"] = 22
print(student)

student["cgpa"] = 9.5
print(student)

student.pop("course")   # remove specific key
del student["age"]      # delete key
student.clear()         # remove all items

# keys
for key in student:
    print(key)

# values
for value in student.values():
    print(value)

# key-value pair
for key, value in student.items():
    print(key, ":", value)

# keys
for key in student:
    print(key)

# values
for value in student.values():
    print(value)

# key-value pair
for key, value in student.items():
    print(key, ":", value)

dict.keys()      # returns all keys
dict.values()    # returns all values
dict.items()     # returns key-value pairs
dict.update()    # update dictionary
dict.get()       # get value safely
student.update({"city": "Ahmedabad"})

students = {
    1: {"name": "Aman", "marks": 85},
    2: {"name": "Ravi", "marks": 90}
}

print(students[1]["name"])
