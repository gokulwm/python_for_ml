"""Create a Bank class with:
- A class attribute bank_name = "SBI".
- A class method change_bank_name() that changes the bank name.
- Create two objects.
- Change the bank name using the class method.
- Print the bank name through both objects.

Expected output:
HDFC
HDFC"""

class bank:
    name = "SBI"
    @classmethod
    def change_bank_name(cls, newname):
        cls.name = newname

b1 = bank()
b2 = bank()
print(b1.name)
print(b2.name)
bank.change_bank_name("RBI")
print(b1.name)
print(b2.name)

"""Problem 2 — Static method
Create a Calculator class with a static method is_even(number).
- Return True if the number is even.
- Return False otherwise.
- Test it using both the class and an object."""

class Calculator:
    @staticmethod
    def is_even(number):
        return number % 2 == 0

print(Calculator.is_even(45))
c1 = Calculator()
print(c1.is_even(90))

"""Problem 3 — Alternative constructor
This is an important real-world use of class methods.

Create a Student class:
- __init__() accepts name and age.
- Create a class method from_string() that accepts a string like "Arun,20".
- It should split the string and return a new Student object."""

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    #@staticmethod it should be class method because inherited classes also should return correct class
    @classmethod
    def from_string(cls, str1):
        lis1 = str1.split(",")
        return cls(lis1[0], lis1[1])

s = Student.from_string("Arun,20")
print(s.name, s.age)