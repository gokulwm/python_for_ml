students = [
    ("Arun", [90, 85, 95]),
    ("Bala", [40, 50, 60]),
    ("Charan", [110, 80, -5, 90]),
    ("Deepa", [30, 35, 40]),
    ("Ezhil", [])
]

def clean_marks(marks):
    return [mark for mark in marks if mark >= 0 and mark <= 100]

def calculate_average(marks):
    if len(marks) == 0:
        return 0
    return sum(marks)/len(marks)

def get_grades(average):
    if average >= 90:
        return 'A'
    if average >= 75:
        return 'B'
    if average >= 60:
        return 'C'
    if average >= 40:
        return 'D'
    return 'F'

def analyse_student(name, marks):
    marks = clean_marks(marks)
    ave = calculate_average(marks)
    grade = get_grades(ave)
    return name, ave, grade

def print_details(**details):
    for key, value in details.items():
        print(f"{key} : {value}")

res = []
for stu in students:
    res.append(analyse_student(stu[0], stu[1]))

res = sorted(res, key=lambda stu : -stu[1])
for stu in res:
    print_details(name=stu[0], average=stu[1], grade=stu[2])
    print()

