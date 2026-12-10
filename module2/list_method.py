a = [20, 43, 0, 45,  23] 
c = sorted(a)
b = a.sort()

print(a)
print(b)
print(c)

del a[::]
print(a)
print(b)
print(c)
a.insert(0, 10)
print(a)
print(a.pop(-2))