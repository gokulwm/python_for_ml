dic1 = {"name" : "Gokul", "age" : 19, "Clg" : "MIT"}
key = dic1.keys()
val = dic1.values()
item = dic1.items()
print(key, type(key))
print(val, type(val))
print(item, type(item))
dic1["Address"] = "Chrompet"
#dynamically updated key, val, item
print(key, type(key))
print(val, type(val))
print(item, type(item))

for key, val in dic1.items():
    print(key, type(key), val, type(val))

dic1.update({
    "age" : 50,
    "sem" : 4
})
print(dic1)
print(dic1.setdefault("age", 18))
print(dic1.setdefault("oo"))
print(dic1)