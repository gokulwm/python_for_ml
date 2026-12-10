student = {
    "name" : "Gokul",
    "age" : 10, 
    "Dept" : "CSE",
    "Marks" : [100, 100, 100, 100, 100]
}
print(student)
student["College"] = "MIT"
student["age"] = 11
student.get("Marks").append(99)
student.pop("Dept")
print(student)

#test 2
scores = {
    "Arun": 85,
    "Bala": 92,
    "Charan": 78,
    "Deepak": 90
}

#printing name and score
tot = 0
highest = 0
name = ""
for stu, score in scores.items():
    print(stu, score)
    tot += score
    if score > highest:
        name = stu
        highest = score
print(f"Total mark : {tot}")
ave = tot / len(scores)
print(f"Average : {ave}")
print(f"Student with highest mark : {name} {highest}")


#test 3 - nested dict

'''Print every student's ID and name.
Calculate each student's total marks.
Calculate each student's average marks.
Find the student with the highest average.
Add a new student with ID 104, name "Deepak" and marks [88, 90, 92].
Update Charan's first mark to 100.'''

students = {
    101: {"name": "Arun", "marks": [80, 90, 85]},
    102: {"name": "Bala", "marks": [70, 75, 80]},
    103: {"name": "Charan", "marks": [95, 92, 98]}
}

high = float('-inf')
name = ""
for stu, details in students.items():
    print(f"Details of {stu} with name {details.get("name")}")
    tot = 0
    for mark in details["marks"]:
        tot += mark
    ave = tot / len(details["marks"])
    if high < ave:
        high = ave
        name = details["name"]
    print(f"Total : {tot}, average : {ave}")

print(f"Student with highest average : {name} with average {high}")
students[104] = {"name" : "Deepak", "marks" : [88, 90, 92]}
for id, det in students.items():
    if det.get("name") == "Charan":
        det["marks"][0] = 100

print(students)
    