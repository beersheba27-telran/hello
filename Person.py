from dataclasses import dataclass
from datetime import date
def get_age(birthdate: date)->int:
    current = date.today()
    return current.year - birthdate.year - (
        (current.month, current.day) < (birthdate.month, birthdate.day)
    )
@dataclass(order=True, kw_only=True)
class Person:
    MIN_AGE = 0
    MAX_AGE = 120
    id: int
    name: str
    birthdate: date
    def __post_init__(self):
        age = get_age(self.birthdate)
        print("age=", age)
        if  age < type(self).MIN_AGE or age > type(self).MAX_AGE:
            raise ValueError(f"age ({age}) should be not less than {type(self).MIN_AGE}\
    and not greater than {type(self).MAX_AGE}")    