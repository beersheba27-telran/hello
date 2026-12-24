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
    def __lt__(self, other: "Person") -> bool:
        result = self.id < other.id
        return result
    def __repr__(self) -> str:
        return f"Person(id={self.id}, name={self.name}, birthdate={self.birthdate})"
            

people: list[Person] = [
    Person(50, "Vasya", date(2000, 1, 1)),
    Person(100, "Sara", date(1990, 1, 20)),
    Person(10, "David", date(1999,1,1))

]
people.sort(key=lambda p: p.birthdate,reverse=True)
print(people)