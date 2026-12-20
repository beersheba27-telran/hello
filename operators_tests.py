import re
from functions import operator_pattern
from unittest_print import print_results, print_test
pattern = operator_pattern()
two_operators = ['a+b-c','a**b**c', 'a//b//c', 'a+b//c','a-b**c']
one_operator = ['a**b', "a//b", 'a**b***c', 'a//b///c']

for op in two_operators:
    print_test(f"op", 2, len(re.findall(pattern,op)))
for op in one_operator:
    print_test(f"op", 1, len(re.findall(pattern,op)))   
print_results()     





