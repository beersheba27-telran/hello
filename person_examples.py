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
            

people: list[Person] = [
    Person(50, "Vasya", date(2000, 1, 1)),
    Person(100, "Sara", date(1990, 1, 20)),
    Person(70, "David", date(1999,1,1))

]
people = sorted(people) #Error: no operator "<" implemented
print(people[2] < people[1])