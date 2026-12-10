def student_details(name, **details):
    print(f"name: {name}")
    for key, value in details.items():
        print(f"{key}: {value}")

student_details(name="Gokul", age=20, dept="CT", clg="MIT", city="Chennai")

#combining *args and **kwargs

def calculate(*args, **kwargs):
    if kwargs.get("operation", "noOperation") == "sum":
        return sum(args)
    if kwargs.get("operation", "nooperation") == "max":
        return max(args)
    if kwargs.get("operation", "nooperation") == "min":
        return min(args)

print(calculate(22, 34, 221, operation="sum"))
print(calculate(22, 34, 221, operation="max"))
print(calculate(22, 34, 221, operation="min"))

def demo(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)

demo(10, 20, 30, name="Gokul", age=20)
#demo(10, age=23, 33, 44) - positional arguments cant come after keyword argument

#so the order of placing arguments in call and function definintion is (normal argument, postional args, keyword args)

def summ(a, *num):
    print(a,num)
    return sum(num) + a

numbers = [12, 33, 4,5,66]
print(summ(*numbers)) #unpacking iterable list gives positional arguments
#same unpacking a dict gives keyword arguments
