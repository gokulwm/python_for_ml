#any type of parent constructor has to be invoked explicitely by the child class constructor

class parent:
    def __init__(self):
        self.name = "Gokul"
class child(parent):
    def __init__(self):
        self.age = 12

c1 = child()
print(c1.age)
#print(c1.name) #since there is no explicit call to parent this attribute is never assigned to child object

class parent:
    def __init__(self):
        self.name = "Gokul"
class child(parent):
    def __init__(self):
        self.age = 12
        super().__init__()

c1 = child()
print(c1.age)
print(c1.name)



"""Problem 1 — Employee hierarchy

Create:
- Employee with constructor arguments name and salary.
- Manager inherits from Employee.
- Manager accepts name, salary, and department.
- Use super() to initialize the parent attributes.
- Add a method display() that prints all three attributes."""

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, dept):
        super().__init__(name, salary)
        self.dept = dept
    def display(self):
        print(self.name)
        print(self.salary)
        print(self.dept)

m1 = Manager("Gokul",494384, "rlcfm")
m1.display()