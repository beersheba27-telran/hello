class InvalidAgeError(ValueError):
    def __init__(self, age: int, *, min_age: int, max_age: int) -> None:
        message = f"age is {age} - {"too young" if age < min_age else "too old"}"
        super().__init__(message)
