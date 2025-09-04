# Write a python program to create three dictionaries, then create one dictionary that
# will contain the other three dictionaries.

student1 = {
    "name": "Rahul",
    "age": 20,
    "grade": "A"
}

student2 = {
    "name": "Priya",
    "age": 21,
    "grade": "B"
}

student3 = {
    "name": "Abhishek",
    "age": 22,
    "grade": "A+"
}

student={
    
    "student1":student1,
    "student2": student2,
    "student3": student3
}

print("combine dictionaries")
print (student)