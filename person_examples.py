from datetime import date
from typing import cast
class Person:
    id: int
    name: str
    birthdate: date
    def __init__(self, id:int, name:str, birthdate: date) -> None:
       self.id = id
       self.name = name
       self.birthdate = birthdate
    def __eq__(self, other: object) -> bool:
        result = False
        if type(self)is  type(other) :
            other = cast(Person, other)
            result = self.id == other.id
        return result    
            

p1: Person = Person(123, "Vasya", date(2000,1,1))
p2: Person = p1
print(p1 is p2)# True
print(p1 == p2)# True
p3: Person = Person(123, "Vasya", date(2000,1,1))
print(p1 is p3)# False
print(p1 == p3)# True
print(p1 == 123)# False