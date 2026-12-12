#in python no two function with similar name and different no of parameters can exist in the same namespace, the latest one will survive

def add(a, b):
    return a+b
def add(a, b, c):
    return a + b + c

#add(10, 20) -> gives error