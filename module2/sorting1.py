#sorting based on custom key and in reverse order

students = [
    ("Arun", 85),
    ("Bala", 92),
    ("Charan", 75),
    ("Deepak", 88)
]

#sorted function is used to sort many collection

res = sorted(students, reverse = True, key = lambda student:student[0])#key = labda function or normal function represents keyword argument accessing in python, language like java only have positional argument passing(arr, true)
print(res)