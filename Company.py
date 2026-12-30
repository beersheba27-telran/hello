from functools import reduce
from typing import Callable

from Employee import Employee
from custom_exceptions import EmployeeAlreadyExists, EmployeeNotFoundError


class Company:
    #Introduce the fields required for implementation of below methods
    #Feel free to introduce any additional helper methods if needed in the class with double underscore prefix (__) as private
    #all method implementations should be as much as possible optimized 
    #Feel free to introduce additional fields and functionality providing best performance
    #All field names should have dubble uderscore prefix (__) for designating private access
    __employees: dict[int, Employee] = {}
    __department_employees: dict[str, set[Employee]] = {}
    def add_employee(self, empl: Employee)->None:
        """
        adds new Employee object
        in the case an Employee with empl.id already exists
         it raises Exception EmployeeAlreadyExistsError
        """
        if empl.id in self.__employees:
            raise EmployeeAlreadyExists(empl.id)
        self.__employees[empl.id] = empl
        #index dict for quick access to the employees 
        self.__department_employees.setdefault(empl.department, set([])).add(empl)
    def get_employee(self,id: int) -> Employee|None:
        """
        returns employee by a given ID
        If such employee doesn't exists it returns None
        """ 
        return self.__employees.get(id, None)
    def remove_employee(self, id: int) -> Employee:
        """
        removes employee by a given ID
        If an employee with a given ID doesn't exist, it raises EmployeeNotFoundError
        """
        if id not in self.__employees:
            raise EmployeeNotFoundError(id)
        empl =  self.__employees.pop(id)
        self.__remove_employee_from_department(empl) 
        return empl
    def __remove_employee_from_department(self, empl: Employee):
        emloyees_in_same_dep = self.__department_employees[empl.department]
        emloyees_in_same_dep.remove(empl)
        if not emloyees_in_same_dep: self.__department_employees.pop(empl.department)
    def get_all_employees(self) -> list[Employee]:
        """
        returns list of all employees 
        If none exists it returns empty list
        """
        return list(self.__employees.values())
    def get_employees_department(self,dep:str) -> list[Employee]:
        """
        returns list of employees working in a given department
        """ 
        return list(self.__department_employees.get(dep, []))
    def get_departments(self)  -> list[str]:
        """
        returns list of departments in which at least one employee works
        """ 
        return list(self.__department_employees.keys())
    def salary_budget(self) -> int:
        """
        returns total salary of all employees
        """
        res: int = reduce(lambda b,cur: b + cur.compute_salary(),
                self.__employees.values(), 0) 
        return res
    def find_employees(self, predicate: Callable[[Employee], bool])->list[Employee]:
        """
        returns employee objects matching a given predicate or empty list if none
        predicate - function taking Employee and returning either True or False in accordance with some condition
        
        """
        return NotImplemented
    def update_salary(self,empl_id: int,*, salary:int|None = None, wage: int|None = None,
                       hours: int|None = None) :
        """
        updates properties required for the salary computation 
        of an employee with a given ID
        Returns nothing (mock 'return NotImplemented' should be removed with an implementation)
        Raises EmpployeeNotFoundError if the employee doesn't exist
        Raises EmployeeTypeError if wage and/or hours are provided, but 'self'
        doesn't reffer an instance of the WageEmployee class (consider function 'isinstance')
        """
        return NotImplemented
    def update_department(self, empl_id: int, dep: str):
        """
        updates department for an employee with a given ID
        raises EmployeeNotFoundError if the employee doesn't exist
        raises EmployeeAlreadyInDepartment if the employee already works in a given department
        """
        return NotImplemented
    def get_employees_age(self, from_age: int, to_age: int)-> list[Employee]:
        """
        returns list of the employeee with age falling into closed range [from_age, to_age]
        or the empty list if none
        """
        return NotImplemented
    def get_employees_month(self, month: int)->list[Employee]:
        """
        returns list of the employees born in a given month of any year
        or the empty list if none
        """
        return NotImplemented
