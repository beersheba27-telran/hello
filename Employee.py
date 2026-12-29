from dataclasses import dataclass
from typing import ClassVar
from Person import Person

@dataclass
class Employee(Person):
    MIN_AGE:ClassVar[int]=18
    MAX_AGE:ClassVar[int]=75
    department: str
    salary: int
   