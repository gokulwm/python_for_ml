a = [1, 2, 3, 4, 5]
print(a)
a[1:4] = {"Gokul", "Key"}
print(a)
a[::] = ("Gok", [1, 2, 3])
print(a)
a[1:4] = dict(name="Hokul", age=19)
print(a)