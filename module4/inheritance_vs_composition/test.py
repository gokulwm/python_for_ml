"""Exercise 1 — Composition

Create:
- Battery with charge() printing "Battery charging".
- Laptop containing a Battery object.
- A Laptop method charge_laptop() that calls the battery's charge() method."""

class Battery:
    def charge(self):
        print("Battery Charging")

class Laptop:
    def __init__(self):
        self.battery = Battery()
    def charge_laptop(self):
        self.battery.charge()

l1 = Laptop()
l1.charge_laptop()

"""Exercise 2 — Independent objects

Create:
- Processor with execute().
- RAM with load_data().
- Computer containing both a Processor and RAM.
Create a method run_program() in Computer that invokes both components."""

class Processor:
    def execute(self):
        print("Processor is Executing")
class RAM:
    def load_data(self):
        print("RAM is loading data")
class Computer:
    def __init__(self):
        self.processor = Processor()
        self.ram = RAM()
    def run_program(self):
        self.ram.load_data()
        self.processor.execute()