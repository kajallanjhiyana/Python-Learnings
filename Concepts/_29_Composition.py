# Composition is an OOP concept in which one class owns and manages objects of another class.

#* House is the parent/container object.
#* Room is the component object.
#* House creates and manages its rooms.
class Room():
    def __init__(self, name):
        self.name = name

class House():
    def __init__(self):
        self.room1 = Room("Kitchen")
        self.room2 = Room("Bedroom")

obj = House()
print(obj.room1.name)
print(obj.room2.name)

#! Important interview point: 
#* Python doesn't automatically destroy contained objects just because the container is deleted. Composition is about logical ownership and lifecycle management, not automatic memory destruction.