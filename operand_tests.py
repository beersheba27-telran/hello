import re
from unittest_print import print_results, print_test
from functions import operand_pattern
pattern = re.compile(operand_pattern()) 
def match_pattern(string:str)->bool:
    return pattern.fullmatch(string) is not None
valid_operands = ["25", "0.25", "-10.05", "abc", "-_1234", "((  ( -a )) ", "-1234) "]
invalid_operands = ["2 5", "0..25", "--10.05", "a bc", "-1234_"]
for operand in valid_operands:
    print_test(f"{operand}", True, match_pattern(operand))
for operand in invalid_operands:
    print_test(f"{operand}", False, match_pattern(operand)) 
print_results()       