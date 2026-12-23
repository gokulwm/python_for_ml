"""Problem 1 — Validated age

Create a Person class with:
- A private attribute __age.
- A property age to retrieve it.
- A setter that accepts only ages between 0 and 120.
- Invalid ages should raise ValueError."""

class Person:
    def __init__(self, age):
        self.__age = age
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self, age):
        if not 0 <= age <= 120:
            raise ValueError("Age is not in range")
        self.__age = age

p1 = Person(90)
print(p1.age)
p1.age = 91
print(p1.age)
#p1.age = 121
print(p1.age)

"""Create a Circle class:
- Constructor accepts radius.
- A read-only property area calculates the circle's area.
- Attempting to assign circle.area = 100 should fail."""

class Circle:
    def __init__(self, radius):
        self.__radius = radius
    @property
    def area(self):
        self.__area = 3.14*(self.__radius**2)
        return self.__area