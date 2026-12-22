def division():
    try:
        dividend = float(input("enter dividend: "))
        divider = float(input("enter divider: "))
        result = dividend / divider
        print (f"result = {result}")
    except ValueError:
        print("should be number") 
    except ZeroDivisionError:
        print("divider should not be zero")       

division()