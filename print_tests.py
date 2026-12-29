
from datetime import date
from typing import Callable
from dataclasses import replace
from WageEmployee import WageEmployee
from custom_exceptions import EmployeeAlreadyExists, EmployeeNotFoundError, InvalidAgeError
from unittest_print import print_test, print_results, has_exception
from Company import Company
from Employee import Employee
departments: list[str] = ["Audit", "Development"]
salaries: list[int] = [10000, 20000]
ids: list[int] = [123, 124, 125, 126]
names: list[str] = ["Vasya", "Fedya", "Masha", "Sergey"]
birthdates: list[date] = [date(2000,1,1), date(1995,10,15), date(1985,12, 24)]
empl1 = Employee(departments[0], salaries[0], id=ids[0],
                 birthdate=birthdates[0], name=names[0])
empl2 = WageEmployee(departments[0], salaries[0], wage=100, hours=10,id=ids[1],
                 birthdate=birthdates[1], name=names[1])
empl3 = Employee(departments[1], salaries[1], id=ids[2],
                 birthdate=birthdates[2], name=names[2])
new_empl = Employee(departments[1], salaries[1], id=ids[3],
                 birthdate=birthdates[2], name=names[3])
employees: list[Employee] = [empl1, empl2, empl3]
company: Company = Company()
def set_company()->None:
    for empl in employees:
        company.add_employee(empl)
   
def reset_company()->None:
    for empl in company.get_all_employees():
        company.remove_employee(empl.id)
def test_company_suit(pt: Callable[[], None])->None:
    set_company()
    pt()
    reset_company()
    #commented code shows that frozen fields cannot be updated
# set_company()
# empl: Employee|None =  company.get_employee(ids[0]) 
# if empl: empl.salary = 100000000 
# reset_company()
##########################################
# Below code shows what should be done for updating object with frozen fields
set_company()
empl: Employee|None =  company.get_employee(ids[0]) 
if empl: 
    empl = replace(empl, salary=100000)
    print_test("salay after update", 100000, empl.salary)
reset_company() 
test_company_suit(lambda: print_test("Total salary budget",41000, company.salary_budget()))    
test_company_suit(lambda: print_test("Should be InvalidAgeError exception",
                            InvalidAgeError,has_exception(lambda: Employee("QA",10000,id=1,
                                                      name="name", birthdate=date(2020,10,10)))  )) 
test_company_suit(lambda: print_test("Should be EmployeeNotFoundError exception",
              EmployeeNotFoundError, has_exception(lambda:company.remove_employee(ids[3])) ))
test_company_suit(lambda: print_test("Should be EmployeeAlreadyExists exception",
      EmployeeAlreadyExists, has_exception(lambda: company.add_employee(employees[0]))))  
test_company_suit(lambda: print_test("Should not be any exception at adding new employee",None,
                     has_exception(lambda: company.add_employee(new_empl)))) 
test_company_suit(lambda: print_test("Should not be any exception at removing existing enployee",None,
                     has_exception(lambda: company.remove_employee(ids[0])))) 
test_company_suit(lambda: print_test(f"employees working in department {departments[0]}",
                        [empl1, empl2], sorted(company.get_employees_department(departments[0]))))
test_company_suit(lambda: print_test(f"employees working in non-existing department ",
                        [], company.get_employees_department('QA')))
def remove_empl2()->None:
    company.remove_employee(ids[1])
    print_test("getting empl2 should return None", None, company.get_employee(ids[1]))
    print_test("removing empl2 should raise exception", EmployeeNotFoundError,
                has_exception(lambda: company.remove_employee(ids[1])))
    print_test(f"In department {departments[0]} empl2 doesn't work", [empl1], company.get_employees_department(departments[0]))

test_company_suit(lambda:remove_empl2())
test_company_suit(lambda: print_test("getting all departments", departments,
                                      sorted(company.get_departments())))
test_company_suit(lambda: print_test("getting all employees", employees, sorted(company.get_all_employees())))


        
    

    

print_results()


