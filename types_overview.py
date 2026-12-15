import re
def is_0_300_number(number:str)->bool:
   """
   checks whether number-string input matches
   number from 0 to 300

   """
   pattern = r"0|300|[12]\d?\d?|3\d?"
   return re.fullmatch(pattern, number) is not None

print(is_0_300_number("0"))#True
print(is_0_300_number("300"))#True
print(is_0_300_number("1"))#True
print(is_0_300_number("2"))#True
print(is_0_300_number("199"))#True
print(is_0_300_number("23"))#True
print(is_0_300_number("239"))#True
print(is_0_300_number("030"))#False
print(is_0_300_number("330"))#False
print(is_0_300_number("1 01"))#False



