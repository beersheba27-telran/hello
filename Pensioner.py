from typing import ClassVar

from Person import Person


class Pensioner(Person):
    MIN_AGE: ClassVar[int] = 67