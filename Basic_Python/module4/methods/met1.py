class student:
    name = "Gokul"
    def __init__(self, age):
        self.age = age

    #Instance Method
    def show(self):
        print(f"Name: {self.name}  age: {self.age}")

    #Static method
    @staticmethod #this enables that no first argument is passed
    def showstat():
        print("From Static method")
        student.name += " M"

    @classmethod
    def showClass(cls, func):
        print("From class method")
        cls.show = func  # can modify method as it is also first class objects

s1 = student(2232)
s1.show()
s1.showstat()
s1.show()
s1.showClass(lambda x : print(f"patched version: {x.name}, {x.age}"))
s1.show()
