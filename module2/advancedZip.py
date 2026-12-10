from itertools import zip_longest

#Value for unmatched pair can be assigned using zip_longest function
names = ["Gokul", "Tito", "Rajasekar", "Ajmal"]
marks = [12, 34, 44]
for name, mark in zip_longest(names, marks, fillvalue="N/A"):
    print(name, mark)

#combining enumerate with zip
adds = ["mambalkam", "Tnagar", "Chrompert"]
for pos, (name, mark, add) in enumerate(zip(names, marks, adds), start=101):
    print(pos, name, mark, add)

#combining zip with list
a = [1, 2, 3]
b = [10, 20, 30]

result = list(zip(a, b))

print(result)