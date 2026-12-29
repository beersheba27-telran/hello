from dataclasses import dataclass, field

from Employee import Employee

@dataclass(frozen=True, kw_only=True, eq=False)
class WageEmployee(Employee):
    wage: int
    hours: int
    def compute_salary(self) -> int:
        return super().compute_salary() + self.wage * self.hours
    

