li = ["Gokul", "Ram", "Sekar", "Sanjay"]
marks ={100, 45, 95, 98}
add = ("r", "rg", 6)
tup = zip(li, marks, add)  #its length is the length of the shortest collections
print(tup, type(tup))
for det in tup:
    print(type(det), det[0], det[1], det[2])
