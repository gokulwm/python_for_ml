a = {"Java": [90, 80], "Python": 85}
b = {"C": 80, "Python": [95, 100]}

a.update(b)
c = a | b
a["Python"].append(110)
c["Python"].append(130)
print(a)
print(b)
print(c, a, b)