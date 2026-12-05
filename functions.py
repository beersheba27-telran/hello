from functools import reduce
from itertools import batched


ascii_printable: str = "".join([chr(code) for code in range(32, 127)])
part_percent = 5
def __get_parts_as_substrings(list_parts_as_lists: list[list[str]])->list[str]:
    result = ["".join(part) for part in list_parts_as_lists]
    return result

def __remove_empty_parts(parts: list[list[str]])->None:
    parts[:] = [part for part in parts if parts]
def __move_leading_spaces(from_: list[str], to_: list[str])->None:
    i = 0
    while i < len(from_) and from_[i] == ' ':
        to_.append(' ')
        i += 1
    del from_[0:i] 
def __move_leading_space_to_previous_parts(parts: list[list[str]])->None:
    if parts[0][0] == ' ':
        first_xxx_part=['x']*3 #xxx
        __move_leading_spaces(parts[0],first_xxx_part)
        parts.insert(0, first_xxx_part) 
    for i in range(1, len(parts)):
        if parts[i][0] == ' ':
            __move_leading_spaces(parts[i], parts[i - 1])   

       
def __get_digit_number(symbol: str, key: str)->int:
    return key.index(symbol)
def __get_digit_symbol(digit: int, key: str)->str:
    return key[digit]
def __num_to_str(number: int, key: str)->str:
    number = abs(number)
    result = "" if number else __get_digit_symbol(0, key)
    while number > 0:
        number, digit = divmod(number,len(key))
        result = __get_digit_symbol(digit, key) + result
    return result    

def __str_to_num(string: str, key: str)->int:
    result = reduce(lambda a, c: a * len(key) +\
                     __get_digit_number(c, key), string, 0) 
    return result 
  
def __get_list_parts(text: str)->list[str]:
    part_length = part_percent * len(text) // 100
    parts: list[list[str]] = [list(p) for p in batched(text, part_length)] # list of mutable parts for updating
    __move_leading_space_to_previous_parts(parts)
    __remove_empty_parts(parts)
    result = __get_parts_as_substrings(parts)
    return result
def __get_list_numbers(text: str, key: str)->list[int]:
    list_parts = __get_list_parts(text)
    result = [__str_to_num(part, key) for part in list_parts]
    return result
def __get_list_ciphers(numbers: list[int], key: str)->list[str]:
    result = [__num_to_str(num, key) for num in numbers]
    return result
def __decipher_list_ciphers(list_ciphers: list[str], key:str)->list[int]:
    result: list[int] = [__str_to_num(cipher, key) for cipher in list_ciphers]
    return result
def __decode_list_parts(code_numbers: list[int], key: str) -> list[str]:
    result: list[str] = [__num_to_str(code, key) for code in code_numbers]
    return result
def cipher_text(plain_text: str, key:str)->list[str]:
    """
    'plain_text' - being ciphered text containing only printable ASCII symbols
    'key' - string containing non-repeated printable ASCII symbols
      as unique symbols for converting from number to string and vice versa
      for example for standard decimal conversions it's '0123456789'but
      for ciphering they will be the different, for example '.-" implies binary conversions
       with two symbols '.' and '-'.
    returns list of ciphered parts of the initial text
    Two steps ciphering algorithm:
    - Text is splitted on groups. Each group, possibly except the last one,
    contains part of the initial text with 5% symbols from the text length
    - Each part is converted from a string presentation to an integer number,
      according to 95-th numeral system (all printable ASCII symbols from space 
      to ~)
    - Each number of a converted part is converted to appropriate string according 
    to symbols of 'key'
    - list of such strings is returned (So far we cannot get from the list string as cipher text)  
    """
    code_numbers = __get_list_numbers(plain_text, ascii_printable)
    result = __get_list_ciphers(code_numbers, key)
    return result
def decipher_list_text(list_text: list[str], key: str) -> str:
    """
    'list_text' - list of the strings presenting ciphered text from 'cipher_text'
    function
    'key' - string containing unique printable ASCII symbols (should equal the key from ciphering)
    Three steps algorithm:
    - convert list_text to list of the numbers in accordance to the 'key'
    - convert list of the numbers to list of the strings by 95-th numeral system 
    - get plain text by joining list of the strings and return it
    """ 
    numbers: list[int] = __decipher_list_ciphers(list_text, key)
    parts: list[str] = __decode_list_parts(numbers, ascii_printable)
    parts[0] = parts[0].removeprefix("xxx")
    result: str = "".join(parts)
    return result