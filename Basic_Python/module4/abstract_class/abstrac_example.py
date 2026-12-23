from abc import ABC, abstractmethod
import math

"""Exercise 1 — Shape hierarchy

Create an abstract class Shape.
- It must have an abstract method area().
- It must have a concrete method describe() that prints "Calculating shape area".
Create:
- Circle, which implements area().
- Rectangle, which implements area().
Use the formulas:
- Circle: \(\pi r^2\)
- Rectangle: \(l \times w\)
Create both objects and call area() and describe()."""

class Shape(ABC):
    def __init__(self):
        self.area = 0
    @abstractmethod
    def calc_area(self):
        print("Hi") #having this uncommented is useless as anyways it not gonna execute, if no explicit call to this is done from child methods
        #pass
    def describe(self):
        print("Calculating shape area")
class Circle(Shape):
    def calc_area(self, r):
        super().calc_area()
        self.r = r
        self.area = math.pi * (r ** 2)
class Rectangle(Shape):
    def calc_area(self, l, w):
        self.l = l
        self.w = w
        self.area = l * w
class Triangle(Shape):
    pass


class A:
    pass
r = Rectangle()
c = Circle()
r.calc_area(34, 23)
c.calc_area(3)
print(r.area)
print(c.area)
r.describe()
c.describe()
#t = Triangle() error because it is abstract since it has not implemented the abstract method
#s = Shape()

Shape.calc_area(c)
Shape.calc_area(A())