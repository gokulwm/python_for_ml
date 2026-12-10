li = ["Gokul", "inb", "rn", "flkern", "rlfnlerkn"]
enum = enumerate(li, start=1010)#each entry is a tuple
print(li, type(li))
print(enum, type(enum))
print(callable(list), callable(enumerate))

for i, name in enum:
    print(i, type(i), name, type(name))
print()

#use of enumerate funtion
for pos, name in enumerate(li, start=101):
    print(pos, name)