"""1. In calculator.py, implement four mathematical functions: addition, subtraction, multiplication and division.
2. In main.py, import the module using an alias.
3. Call all four functions with suitable arguments.
4. Print their results.
5. Add a variable called APP_NAME to calculator.py and access it from main.py."""

def addition(a, b):
    return a+b
def subtraction(a, b):
    return a-b
def multiplication(a, b):
    return a*b
def division(a, b):
    if b == 0:
        raise ValueError("Division by Zero is not possible")
    return a / b
APP_NAME = "Calculator"