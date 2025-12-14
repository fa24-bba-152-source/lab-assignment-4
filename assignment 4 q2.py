class Vehicle:
    def move(self):
        return "The vehicle is moving."
    
class Boat(Vehicle):
    def move(self):
        return "The boat is sailing on water."


class Plane(Vehicle):
    def move(self):
        return "The plane is flying in the sky."

v = Vehicle()
b = Boat()
p = Plane()
vehicles = [v, b, p]

for item in vehicles:
    print(item.move())
