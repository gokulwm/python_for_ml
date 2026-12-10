class Vehicle:
    __category = "vehicle"
    @property
    def show(self):
        return self.__category
    @show.setter
    def modify(self, str1):
        if not isinstance(str1, str):
            raise TypeError("Incompatible type")
        self.__category = str1

v1 = Vehicle()
print(v1.show)
v1.modify = "jncr" #setter is called
print(v1.show)
v1.modify = 90
print(v1.show)