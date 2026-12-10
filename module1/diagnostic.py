#30-11-2026

#q1)
'''x = 10
print(type(x))
x = "Gokul"
print(type(x))

#q2
a = "10"
b = 20
print(a + str(b))
print(int(a) + b)

#q3
print(bool(0))
print(bool(1))
print(bool(False))
print(bool(""))
print(bool("False"))
print(bool([]))

#q4)
a = 17
b = 5
print(a // b)
print(a / b)
print(a % b)
print(a ** 2)

#q5)
a = 100
b = a
a = 200
print(a, b)

#q6)
inp = input("Enter your age : ")
print(inp + 5)
'''

#test
name = str(input("Enter the Name : "))
age = int(input("Enter the Age : "))
cgpa = float(input("Enter your CGPA : "))
print("-------STUDENT DETAILS--------")
print("Name : ", name)
print("Age : ", age)
print("CGPA : ", cgpa)
print("Age After 5 years : ", age + 5)
print("------DATA TYPE------")
print("Name : ", type(name))
print("age : ", type(age))
print("CGPA : ", type(cgpa))


print("----Calculator----")
n1 = int(input("Enter num 1 : "))
n2 = int(input("Enter num 2 : "))
print("Addition : ", n1 + n2)
print("Subtraction : ", n1 - n2)
print("Multipplication : ", n1 * n2)
print("Division : ", n1 / n2)
print("Floor division : ", n1 // n2)
print("Modulo : ", n1 % n2)
print("power : ", n1**n2)