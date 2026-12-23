employees = [
    {"name": "Arun", "salary": 50000},
    {"name": "Bala", "salary": 70000},
    {"name": "Charan", "salary": 45000},
    {"name": "Deepak", "salary": 70000}
]
#Write code to sort employees by salary in descending order.
result = sorted(employees, key=lambda emp:emp["salary"], reverse=True)
print(result)

sample = {
    101: {"name": "Arun", "marks": [80, 90, 85]},
    102: {"name": "Bala", "marks": [70, 75, 80]},
    103: {"name": "Charan", "marks": [95, 92, 98]}
}

res = dict(sorted(sample.items(), key=lambda stu : -sum(stu[1]["marks"])))
print(res)