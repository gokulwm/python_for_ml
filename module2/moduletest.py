students = {
    101: {"name": "Arun", "marks": [80, 90, 85]},
    102: {"name": "Bala", "marks": [70, 75, 80]},
    103: {"name": "Charan", "marks": [95, 92, 98]},
    104: {"name": "Deepak", "marks": [88, 90, 92]}
}

"""Write a program to:
1. Calculate total and average for every student.
2. Identify the student with the highest average.
3. Create a new dictionary containing only students whose average is at least 85.
4. Sort those students by average descending, then name ascending."""

highest = 0
highid = 0
highave = {}
for id, details in students.items():
    tot = 0
    for mark in details["marks"]:
        tot += mark
    ave = tot / len(details["marks"])
    print(f"id : {id} {details} total : {tot} average : {ave}")
    if highest < ave:
        highest = ave
        highid = id
    if ave >= 85:
        highave.update({id : {"name" : details["name"], "marks" : details["marks"], "ave" : ave}})
highave = dict(sorted(highave.items(), key=lambda stu:(-stu[1]["ave"], stu[1]["name"])))
print(highave)


#Solve without using set() as the final output because ordinary sets don't preserve the required insertion order.
numbers = [4, 2, 4, 5, 2, 6, 5, 7]
res = []
set1 = set()
for num in numbers:
    if num not in set1:
        res.append(num)
        set1.add(num)
print(numbers, res)


"""Produce a dictionary:
{    "java": 3,    "python": 2,    "c": 1}



Use dictionary operations rather than an external library."""

words = ["java", "python", "java", "c", "python", "java"]
dictres = {}
for word in words:
    dictres.update({word : dictres.setdefault(word, 0) + 1})
print(dictres)


"""Write a program to:
1. Combine the lists into a dictionary using zip().
2. Print each student's position starting at 1 using enumerate().
3. Create a new dictionary containing only scores above 80.
4. Sort the resulting dictionary entries by score descending."""

names = ["Arun", "Bala", "Charan", "Deepak"]
scores = [85, 92, 78, 95]

dictres1 = dict(zip(names, scores))
for id, (name, score) in enumerate(zip(names, scores), start=1):
    print(id, name, score)
dicres2 = {name : mark for name, mark in dictres1.items() if mark > 80}
print(dicres2)
dicres2 = dict(sorted(dicres2.items(), key=lambda stu: stu[1], reverse = True))
print(dicres2)



products = [
    {"name": "Laptop", "price": 60000, "category": "Electronics"},
    {"name": "Phone", "price": 30000, "category": "Electronics"},
    {"name": "Chair", "price": 5000, "category": "Furniture"},
    {"name": "Table", "price": 10000, "category": "Furniture"},
    {"name": "Headphones", "price": 2000, "category": "Electronics"}
]

"""Write a program to:
1. Extract all product names using list comprehension.
2. Create a set of unique categories.
3. Create a dictionary mapping each category to its total product value.
4. Sort products by price descending.
5. Identify the most expensive product."""

names = [name["name"] for name in products]
print(names)

set1 = {cat["category"] for cat in products}
print(set1)

categ = {}
for item in products:
    categ.update({item["category"]: item["price"] + categ.setdefault(item["category"], 0)})
print(categ)

products = sorted(products, key=lambda prod : -prod["price"])
print(products)

expensive = dict(products[0])
print(expensive)