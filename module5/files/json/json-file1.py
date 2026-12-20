import json

stu = [{"Name": "Gokul M", "Age": 24, "Marks": [23, 43, 42], "Subjects": ["KJNFV", "VKN", "RFKRF"]},
       {"Name": "GM", "Age": 24, "Marks": [23, 43, 42], "Subjects": ["Krvr", "VgerN", "tgF"]}, 
       {"Name": "ul M", "Age": 24, "Marks": [23, 43, 42], "Subjects": ["KJNFV", "VKN", "RFKRF"]}]
with open("students.json", "w") as file:
    json.dump(stu, file, indent=4)
with open("students.json", "r") as file:
    li = json.load(file)
    highave = 0
    highstu = {}
    for student in li:
        print(student["Name"])
        ave = sum(student["Marks"])/len(student["Marks"])
        print(ave)
        if ave > highave:
            highave = ave
            highstu = student.copy()
print(highstu)
li.append({"Name": "knl", "Age": 53, "Marks": [35, 54, 24], "Subjects": ["rflkm", "rfmt", "glktg"]})
with open("students.json", "w") as file:
    json.dump(li, file, indent=4)