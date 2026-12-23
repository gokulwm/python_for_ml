class A:
    def show(self):
        print("A")
class B:
    def show(self):
        print("B")
class C(A):
    def show(self):
        print("C")
class D(B):
    def show(self):
        print("D")
class E(C, D):
    def show(self):
        print("E")

print(E.__mro__)