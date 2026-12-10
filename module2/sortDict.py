employees = [
    {"name": "Arun", "salary": 50000},
    {"name": "Bala", "salary": 70000},
    {"name": "Charan", "salary": 45000},
    {"name": "Deepak", "salary": 70000}
]
#Write code to sort employees by salary in descending order.
result = sorted(employees, key=lambda emp:emp["salary"], reverse=True)
print(result)