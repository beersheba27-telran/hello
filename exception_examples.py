def division():
    try:
        dividend = float(input("enter dividend: "))
        
    except ValueError:
        print("dividend should be a number") 
    else:
        try:
            divider = float(input("enter divider: "))
            result = dividend / divider
            print (f"result = {result}") 
        except ValueError:
            print("divider should be a number")       
        except ZeroDivisionError:
            print("divider should not be zero")       

division()