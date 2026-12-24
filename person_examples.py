from dataclasses import dataclass
from datetime import date
@dataclass(order=True)
class Person:
    id: int
    name: str
    birthdate: date
   

people: list[Person] = [
    Person(50, "Vasya", date(2000, 1, 1)),
    Person(100, "Sara", date(1990, 1, 20)),
    Person(10, "David", date(1999,1,1))

]
p1 = Person(50, "Vasya", date(2000, 1, 1))
people.sort()
print(p1 == people[0])
print(people)