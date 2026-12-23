#ways of creation dictionary

dic1 = {"name" : "Gokul", "age" : 19, "Clg" : "MIT"}
print(dic1)
dic2 = dict(name="Gokul", age=19, clg="MIT")
print(dic2)
dic3 = dict([("name", "Gokul"), ("age", 19), ("Clg", "MIT")])
print(dic3)
dic4 = {}
print(type(dic4))
keys = ["name", 'age', "clg"]
value = ["Gokul", 19, "MIT"]
dic5 = dict(zip(keys, value))
print(dic5)
dic50 = dict.fromkeys(["Maths", "Science"], 0)#(iterable, default key to all)
print(dic50)
del dic5["name"]
print(dic5)
#dic6 = dic4[::] slicing cannt be done in dict

#Accessing value from its key


print(dic2["age"])
#print(dic2["address"]) raises key error if key is not present
print(type(dic2.get("address")))  #returns None if key is not present
print(dic2.get("address", "My address"))

#adding element and deleting element


dic2["age"] = 234  #update
print(dic2)
dic2["address"] = "3, Ganapathy street, west mambalam"  #addition of key-value
print(dic2)

#deleting key


print(dic2.popitem())#deletes the last inserted key and returns the pair
print(dic2)
#print(dic2.pop("address"))#if not present raises key error
del dic2["name"] #if not present raises key error
print(dic2)

#anamolous
'''

print(None)'''