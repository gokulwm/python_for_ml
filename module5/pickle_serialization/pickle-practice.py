import pickle
"""pickle is nothing but used to serialize and deserialise python object just like having exact methods like json"""


"""1. Create a Student class with name, registration_number, and marks attributes.
2. Create three student objects.
3. Store those objects in a list.
4. Serialize the list into a file named students.pkl.
5. Load the contents into a new variable.
6. Print each student's name, registration number, and average marks.
7. Add another student to the loaded list and save the updated list again."""

class Student:
    def __init__(self, name, reg, marks):
        self.name = name
        self.reg = reg
        self.marks = marks.copy()
s1 = Student("Gokul", 40843, [39, 33, 20])
s2 = Student("fckm", 30243, [90,43,23])
s3 = Student("lkfr", 40832, [39, 42, 22])
lis = [s1, s2, s3]
with open("students.pkl", "wb") as file:
    pickle.dump(lis, file)
lis2=[]
with open("students.pkl", "rb") as file:
    lis2 = pickle.load(file)
    for stu in lis2:
        print(stu.name, stu.reg, stu.marks)

lis2.append(Student("jkng5y", 56665, [45, 34, 66]))
with open("students.pkl", "wb") as file:
    pickle.dump(lis2, file)


lis = [304, 353, 43]
pickledobject = pickle.dumps(lis)
print(pickledobject, type(pickledobject))
print(pickle.loads(pickledobject))