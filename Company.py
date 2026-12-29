from functools import reduce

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
