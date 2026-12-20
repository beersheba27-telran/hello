from functions import are_parentheses_balanced
from unittest_print import print_results, print_test
balanced = ['','()','(12 (4 (*()))acd)','(kuku()r(h))']
unbalanced = ['(', ')', '(12 (4 (*())acd)', '(kuku()r(h)']
for e in balanced:
    print_test(f"{e}", True, are_parentheses_balanced(e))
for e in unbalanced:
    print_test(f"{e}", False, are_parentheses_balanced(e))
print_results()