"""Create a Vehicle parent class with:
- brand
- A method start() that prints "Vehicle started".
Create two child classes:
- Car, with a method drive().
- Bike, with a method ride()."""

class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"{self.brand} Vehicle started")

class Car(Vehicle):
    def __init__(self, brand):
        super().__init__(brand)
    def drive(self):
        print(f"{self.brand} 4 wheeler is driving")

class Bike(Vehicle):
    def __init__(self, brand):
        super().__init__(brand)
    def ride(self):
        print(f"{self.brand} 2 wheeler is riding")


c1 = Car("rr")
b1 = Bike("KL")

c1.start()
c1.drive()
b1.start()
b1.ride()
