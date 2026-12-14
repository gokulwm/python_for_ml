class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark
    def __eq__(self, obj):
        if not isinstance(obj, Student):
            return NotImplemented
        return self.name == obj.name and self.mark == obj.mark
    

s1 = Student("Arun", 90)
s2 = Student("Arun", 90)

print(s1 == s2)# normally returns based on identity of object