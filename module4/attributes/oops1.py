class oop1:
    def __init__(self, name):
        self.name = name
        self.othername = name+name
    '''def __init__(self):
        self.name = ""  ''' #never overloading constructor, it never uses two constructor if both constructors are present in the class it just discards the previousone and starts using this one
    def show(self):
        self.num = 22  #object attributes can be created in any methods but generally not advisable as good practice to create new variable in instance method
        return self.name
    #overloading is different in python

o1 = oop1("Gokul")
print(o1.name, o1.othername)
#print(o1.num)  doesnt have until now

print(o1.show())
print(oop1.show(o1), o1.num)#one way of calling instance method

o1.__init__("jama")#this is possible in python
print(o1.name)

#class and object attributes
print(o1.__dict__)
print(oop1.__dict__)