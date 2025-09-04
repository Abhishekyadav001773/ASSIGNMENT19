
# 9. Write a python program to merge two python dictionaries into one dictionary.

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

student1.update(student1)
print (student1)