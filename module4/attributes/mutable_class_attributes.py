class student:
    stu = []

s1 = student()
s2 = student()
print(s1.stu)
print(s2.stu)
print(student.stu)

s1.stu = [22] #creates obj level attribute
print(s1.stu)
print(s2.stu)
print(student.stu)

student.stu.append(3443)
print(s1.stu)
print(s2.stu)
print(student.stu)