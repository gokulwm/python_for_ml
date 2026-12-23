#In Python to represent variable argument we use *args as a syntax

def calculate(*numbers):
    add = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    average = add / len(numbers)
    return add, minimum, maximum, average

print(calculate(890, 2309, 30, 22))

def student_report(name, *marks):
    tot = sum(marks)
    ave = tot / len(marks)
    print(f"Name : {name}")
    print(f"Marks : {marks}")
    print(f"Total : {tot}")
    print(f"Average : {ave}")

student_report("Gokul M", 98, 99, 100)

