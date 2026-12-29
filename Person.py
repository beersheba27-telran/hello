from dataclasses import dataclass
from datetime import date
from typing import ClassVar

from custom_exceptions import InvalidAgeError
def get_age(birthdate: date)->int:
    current = date.today()
    return current.year - birthdate.year - (
        (current.month, current.day) < (birthdate.month, birthdate.day)
    )
@dataclass(eq=False, kw_only=True, frozen=True)
class Person:
    MIN_AGE:ClassVar[int]=0
    MAX_AGE:ClassVar[int]=120
    id: int
    name: str
    birthdate: date
    def _sort_key(self):
        return self.id
    def __eq__(self, other: object):
        if not isinstance(other, Person):
            return NotImplemented
        return self._sort_key() == other._sort_key()

    def __lt__(self, other: object):
        if not isinstance(other, Person):
            return NotImplemented
        return self._sort_key() < other._sort_key()

    def __hash__(self):
        return hash(self._sort_key())
    def __post_init__(self):
          age = get_age(self.birthdate)
          print("age=", age)
          if  age < type(self).MIN_AGE or age > type(self).MAX_AGE:
            raise InvalidAgeError(age, type(self).MIN_AGE, type(self).MAX_AGE)