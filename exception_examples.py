MIN_AGE = 6
MAX_AGE = 18
def get_age() -> int|str:
    try:
        result = int(input("Enter age -> "))
        
        if  result > MAX_AGE:
            raise ValueError(f"age cannot be greater than {MAX_AGE}")
        if result < MIN_AGE:
            raise ValueError(f"age cannot be less than {MIN_AGE}")
        return result
    except ValueError as e:
        result = str(e)
        return result
    finally:
        print("Logging")

print (f"age is {get_age()}")