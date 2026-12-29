from Child import Child
from Employee import Employee
from datetime import date

from Pensioner import Pensioner
from Person import Person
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
# e1 = Employee(id=123, name="David", birthdate=date(2020,1,1),salary=3000,
#                  department="Audit") ValueError exception because of wrong Employee age
p10 = Person(id=123, name="David", birthdate=date(2020,1,1))
print(p10)
ch10 = Child(id=1230, name="David", birthdate=date(2020,1,1)) #OK
#ch10 = Child(id=1230, name="David", birthdate=date(2000,1,1)) #Exception
pen1 = Pensioner(id=126, name="Boris", birthdate=date(1950,1,1))#OK
#pen1 = Pensioner(id=126, name="Boris", birthdate=date(2020,1,1)) #Exception

