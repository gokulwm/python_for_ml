#default argument

"""Create a Calculator class with an add() method that supports:
- Two numbers.
- Three numbers.
- Four numbers.
Use default arguments. Don't define multiple add() methods."""

class Calculator:
    @staticmethod
    def add(a, b, c = 0, d = 0):
        return a+b+c+d

print(Calculator.add(12, 3))
print(Calculator.add(10, 20, 30))
print(Calculator.add(10, 20, 30, 40))