# HW 19 definition

## Custom exceptions in the module custom_exceptions
### EmployeeTypeError
- extends TypeError
- raised in update_salary method if it takes wage or/and hours values for update but the 'self' doesn't reffer WageEmployee
### EmployeeAlreadyInDepartment
- extends ValueError
- raised in the method update_department if an employee is already in a given department for update
## Write implementation of the methods so far returning NotImplemented. See comments for these methods in the module Company
## Write tests for new methods of the class Company in the module print_tests
- only for testing of the method find_employees, introduce a predicate allowing finding employees having salary for some range. Notice that a predicate may designate any condition






























