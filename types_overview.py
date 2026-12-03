def my_str(number: int) -> str:
    sign = ""
    result = "0"
    if number < 0:
        sign = "-"
        number = -number
    if number > 0:
        zero_code = ord("0")
        result = "" 
        base = 10 
        while number > 0:
            number, digit = divmod(number, base)
            digit_symbol = chr(zero_code + digit)  
            result = digit_symbol + result 
    return sign + result
def __get_digit(symb:str, base: int)->int:
    zero_code = ord("0")
    result = ord(symb) - zero_code
    return result
print(my_str(123) + "kuku")  # "123kuku"  
print(my_str(-123) + "kuku")  # "-123kuku"     
def my_int(number_str: str)->int:
    negative = 1
    if number_str.startswith("-") :
        number_str = number_str[1:]
        negative = -1 
    result = 0
    if number_str:
        base = 10
        for c in number_str:
            result = result * base + __get_digit(c, base) 
    return result * negative 
print (my_int("123") + 3) #126 
print (my_int("-123") + 3) #-120       


