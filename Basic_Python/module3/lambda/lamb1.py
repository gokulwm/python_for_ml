
cube = lambda x : x**3
maximum = lambda x, y : x if x > y else y
print(cube(9))
print(maximum(2, 3))

students = [
    ("Arun", 85),
    ("Bala", 95),
    ("Charan", 75),
    ("David", 95)
]
"""Sort the students:
1. By marks in descending order.
2. By marks in descending order, and if marks are equal, by name alphabetically."""

students = sorted(students, key=lambda stu:-stu[1])
print(students)
students = sorted(students, key=lambda stu:(-stu[1], stu[0]))
print(students)

lam1 = lambda x : [x**2, x**8]
print(lam1(3))