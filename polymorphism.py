# Parent class
class Vehicle:
    def move(self):
        pass  # placeholder method


# Child classes with different implementations
class Car(Vehicle):
    def move(self):
        return "Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"


class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"


# Create objects
car = Car()
plane = Plane()
boat = Boat()

# Test outputs
print(car.move())    # Driving 🚗
print(plane.move())  # Flying ✈️
print(boat.move())   # Sailing ⛵
