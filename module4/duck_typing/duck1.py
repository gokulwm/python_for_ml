#duck typing is nothing but having different objects with same method without any relationship like inheritance
"""Create three unrelated classes:
- PDF with open() printing "Opening PDF".
- Image with open() printing "Opening Image".
- Video with open() printing "Playing Video".
Create a function open_file(obj) that calls obj.open().

Test all three objects. Do not use inheritance."""

class PDF:
    def open(self):
        print("Opening PDF")
class Image:
    def open(self):
        print("Opening Image")
class Video:
    def open(self):
        print("Playing Video")
def open_file(obj):
    obj.open()
list1 = [PDF(), Image(), Video()]
for lis in list1:
    open_file(lis)

'''Create:
- Duck with fly() and swim().
- Airplane with fly().
- Fish with swim().
Write two functions:
def make_it_fly(obj):, def make_it_swim(obj):
Test each function only with compatible objects.'''

class Duck:
    def fly(self):
        print("Duck is Flying")
    def swim(self):
        print("Duck is swimming")
class Airplane:
    def fly(self):
        print("Plane is Flying")
class Fish:
    def swim(self):
        print("Fish is swimming")

def make_it_fly(obj):
    obj.fly()
def make_it_swim(obj):
    obj.swim()

lis1 = [Duck(), Airplane(), Fish()]
for li in lis1:
    if type(li) == Duck:
        make_it_fly(li)
        make_it_swim(li)
    elif type(li) == Airplane:
        make_it_fly(li)
    elif type(li) == Fish:
        make_it_swim(li)