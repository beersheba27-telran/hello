from InvalidAgeError import InvalidAgeError
MIN_AGE = 6
MAX_AGE = 18
def get_age() -> int|str:
    try:
        result = int(input("Enter age -> "))
        if not MIN_AGE <= result <= MAX_AGE:
            raise InvalidAgeError(result, min_age=MIN_AGE, max_age=MAX_AGE)
        return result
    except ValueError as e:
        result = str(e)
        return result
    finally:
        print("Logging")

print (f"{get_age()}")