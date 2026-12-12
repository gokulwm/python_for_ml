"""Implement this hierarchy:
- Person: constructor initializes name.
- Employee(Person): constructor initializes salary.
- Manager(Employee): constructor initializes department.
Use super() at each level. Create a Manager object and print all three attributes."""

class Person:
    def __init__(self, name):
        self.name = name
class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary
class Manager(Employee):
    def __init__(self, name, salary, dept):
        super().__init__(name, salary)
        self.dept = dept

m1 = Manager("Gokul", 340044, "kfr")
print(m1.name)
print(m1.salary)
print(m1.dept)