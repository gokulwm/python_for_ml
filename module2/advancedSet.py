java_students = {101, 102, 103}
python_students = {102, 103, 104}
print(f"Students enrolled in both course{java_students & python_students}")
print(f"Students Enrolled in atleast one course{java_students | python_students}")
print(f"Pure Java students{java_students - python_students}")
print(f"Pure Python Students{python_students - java_students}")
print(f"Students enrolled in only one course{java_students ^ python_students}")
s1 = {101, 102}
print(f"Is {101, 102} subset of java : {s1<=java_students}")
print(f"Is java parent set of {s1} : {s1 >= java_students}")
print(f"Are {s1} {java_students} disjoint sets : {s1.isdisjoint(java_students)}")