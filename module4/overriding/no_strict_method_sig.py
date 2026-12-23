class A:
    def show(self):
        print("Parent")
class B(A):
    def show(self, name): #this is overrding, but no strict method seignature is followed
        print(name, "from Child")

b1 = B()
b1.show("Gokul")

"""Create:
- Parent class Payment with a method process_payment() that prints "Processing generic payment".
- Child class UPIPayment that overrides the method and prints "Processing UPI payment".
- Child class CardPayment that overrides the method and prints "Processing card payment".
Create objects of all three classes and call the method."""

class Payment:
    def process_payment(self):
        print("Processing generic payment")
class UPIPayment(Payment):
    def process_payment(self):
        print("Processing UPI payment")
class CardPayment(Payment):
    def process_payment(self):
        print("Processing Card payment")

c = CardPayment()
c.process_payment()
u = UPIPayment()
u.process_payment
p = Payment()
p.process_payment()

"""Create:
- Vehicle with start() printing "Vehicle engine started".
- Car inherits Vehicle and overrides start().
- The overridden method must first execute the parent's start() and then print "Car is ready to drive"."""

class Vehicle:
    def start(self):
        print("Vehicle engine started")
class Car(Vehicle):
    def start(self):
        super().start()
        print("Car is ready to drive")

c1 = Car()
c1.start()