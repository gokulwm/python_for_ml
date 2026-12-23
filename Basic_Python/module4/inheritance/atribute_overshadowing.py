class Vehicle:
    category = "vehicle"
    @classmethod
    def show(cls):
        print(cls.category)

class Car(Vehicle):
    category = "Car"  #Shadows the previous category in parent class

print(Vehicle.show())
print(Car.show())

