
class Father:
    def show(self):
        print("Father")

class Mother:
    def show(self):
        print("Mother")

class Child(Mother, Father):
    pass

c1 = Child()
c1.show()#Based on MRO

"""Create three classes:
- Camera with take_photo().
- MusicPlayer with play_music().
- SmartPhone(Camera, MusicPlayer) with make_call().
Create a smartphone object and call all three methods."""

class Camera:
    def take_photo(self):
        print("Taking Photo...")

class MusicPlayer:
    def play_music(self):
        print("Playing Music...")

class SmartPhone(Camera, MusicPlayer):
    def make_call(self):
        print("Calling...")

s1 = SmartPhone()
s1.make_call()
s1.play_music()
s1.take_photo()

class A:
    def show(self):
        print('A')
class B(A):
    def show(self):
        print("B")
        super().show()
class C(A):
    def show(self):
        print("C")
        super().show()
class D(C, B):
    def show(self):
        print("D")
        super().show()

d1 = D()
d1.show()
print(D.__mro__)
print(B.mro())
print(C.__mro__)
print(A.mro())