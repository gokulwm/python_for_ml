from dataclasses import dataclass, field

"""Exercise 1 — Basic dataclass

Create a Product dataclass with:
- name: str
- price: float
- quantity: int
Create two objects with identical values and test their equality. Print one object to observe its representation.

Exercise 2 — Defaults

Create an Employee dataclass with:
- name: str
- department: str = "Engineering"
- salary: float = 0.0
Create one object using only the name and another with all three values.

Exercise 3 — Mutable defaults

Create a Course dataclass with:
- name: str
- students: list, with an independent empty list for every object.
Create two courses, add a student to one, and verify the other remains unchanged.

Exercise 4 — Frozen dataclass

Create a Coordinate dataclass with frozen=True and fields x and y. Try modifying one field and observe the result."""

@dataclass
class Product:
    name: str
    price: float
    quantity: int

p1 = Product("KN", 3409.4, 90)
p2 = Product("KN", 3409.4, 90)
print(p1)
print(p2)
print(p1 == p2)


@dataclass
class Employee:
    name: str
    department: str = "Engineering"
    salary: float = 0.0

e1 = Employee("Gokyl")
print(e1)

@dataclass
class Course:
    name: str
    students: list = field(default_factory=list)

c1 = Course("Maths")
c2 = Course("Science")
c1.students.append("Gokuil")
print(c1, c2)

@dataclass(frozen=True)
class Point:
    x:int
    y:int

p1 = Point(2, 2)
#p1.x = 2 #gives out error

#Comparison dataclass

@dataclass(order = True)
class A:
    a:int
    b:int
a1 = A(12, 23)
a2 = A(12, 23)
print(a1 < a2)
print(a1 > a2)
print(a1 == a2)

#print(Point(2, 2) < p1) #not possible without order parameter