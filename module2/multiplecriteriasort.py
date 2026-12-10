#multi criterai sorting - does stable sort in general

stu = [
    ("Gokul", 67), 
    ("Kes", 33),
    ("Ram", 33),
    ("Gokul", 90)
]

res = sorted(stu, key=lambda student: (student[0], -student[1]), reverse=True) #reverse is for primary criteria
print(res)

res = sorted(stu, key=lambda student: -student[1])
print(res)