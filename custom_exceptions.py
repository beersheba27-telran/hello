class EmployeeNotFoundError(KeyError):
    def __init__(self, empl_id: int) -> None:
        message = f"enployee with id {empl_id} not found"
        super().__init__(message)


class EmployeeAlreadyExists(ValueError) : 
    def __init__(self, empl_id: int) -> None:
        message = f"Employee with id {empl_id} already exists"
        super().__init__(message) 

class InvalidAgeError(ValueError):
    def __init__(self, age: int, min_age: int, max_age: int):
        if min_age > max_age: min_age, max_age = max_age, min_age
        message = f"age {age} is wrong value should be in [{min_age}, {max_age}]"
        super().__init__(message)
 

