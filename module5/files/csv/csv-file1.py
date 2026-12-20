import csv


with open("student.csv", "w", newline="") as file:
    dwriter = csv.writer(file)
    dwriter.writerow(["Name", "Age", "Marks"])
    dwriter.writerows([["Gokul",19,92], ["Rahul",20,85], ["Arun",19,78], ["Karthik",21,95]])

"""1. Reads the CSV using csv.DictReader.
2. Prints every student's name.
3. Calculates the average marks.
4. Identifies the student with the highest marks.
5. Creates a new CSV called high_performers.csv containing only students whose marks are greater than or equal to 90."""

highperform = []
with open("student.csv", "r", newline="") as file:
    dreader = csv.DictReader(file)
    ave = 0
    high = 0
    highstu = {}
    for stu in dreader:
        print(stu["Name"])
        ave += int(stu["Marks"])
        if high < int(stu["Marks"]):
            high = int(stu["Marks"])
            highstu = stu.copy()
        if int(stu["Marks"]) >= 90:
            highperform.append(stu)
with open("high_performers.csv", "w", newline="") as file:
    dwriter = csv.DictWriter(file, fieldnames=["Name", "Age", "Marks"])
    dwriter.writeheader()
    dwriter.writerows(highperform)