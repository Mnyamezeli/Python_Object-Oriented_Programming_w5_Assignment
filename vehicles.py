# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


# Subclasses with their own version of move()
class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")


class Bicycle(Vehicle):
    def move(self):
        print("Pedaling along the path 🚲")


class Airplane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")


class Boat(Vehicle):
    def move(self):
        print("Sailing on the water 🚤")


# Each one runs its own version of move()
vehicles = [Car(), Bicycle(), Airplane(), Boat()]

for v in vehicles:
    v.move()  

