#Function as first class object 

def add(a, b):
    return a + b

operation = add

print(operation(10, 20))
print(add(5, 6))

#passing function as argument

def first():
    print("First function")

def second(func):
    print("Starting")
    func()
    print("Finished")

second(first)

"""Write a function called apply_operation that accepts:
- Two numbers.
- A function as its third argument.
It should execute that function using the two numbers and return the result.

Test it using separate add, subtract and multiply functions."""

def apply_operation(num1, num2, operation):
    return operation(num1, num2)

def add(num1, num2):
    return num1+num2
def subtract(num1, num2):
    return num1-num2
def multiply(num1, num2):
    return num1*num2

print(apply_operation(12, 22, add))