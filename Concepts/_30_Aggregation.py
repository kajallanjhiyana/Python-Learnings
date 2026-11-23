#Aggregation is an OOP concept in which one class contains or uses objects of another class, but those objects can exist independently.

#* - Students still exist.
#* - Students can join another school.
#* - Students have their own independent identity.

class School:
    def __init__(self, students):
        self.students = students

class Student:
    def __init__(self, name):
        self.name = name 

Priya = Student("Priya")
Priyanka = Student("Priyanka")
obj = School([Priya, Priyanka])
print(obj.students[0].name)
print(obj.students[1].name)

#! aggregation is a weak HAS-A relationship where one class contains references to objects of another class, but those objects can exist independently of the containing class."
