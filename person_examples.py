from Employee import Employee
from datetime import date
employees: list[Employee] = [
    Employee(id=120, name="Vasya", birthdate=date(2000,1,1),salary=1000,
             department="QA"),
    Employee(id=124, name="Sara", birthdate=date(1990,1,1),salary=2000,
                department="Development"),
    Employee(id=123, name="David", birthdate=date(1999,1,1),salary=3000,
                 department="Audit")            
]
employees.sort()
print(employees)
e1 = Employee(id=123, name="David", birthdate=date(2020,1,1),salary=3000,
                 department="Audit")


