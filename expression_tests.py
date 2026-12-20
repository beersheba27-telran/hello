import re
from functions import pattern_for_expr
from unittest_print import print_results, print_test

valid1 = " (a+20* ( 10 - c12) //  1000 ) ** 3 *-10"
valid2 = " ( (-abc) ) "
valid3 = " -10.25 //-3 "
valid_exprs = ["(a+20* (10 - c12) // 1000) ** 3 *-10",\
               " ( (-abc) ) ", " 10.25 //-3 "]
invalid1_1 = "(a+20* (10 - c12) // 1000) ** 3 *- 10" #space after sign - 10
invalid1_2 = "(a+20* ((10 - c12) // 1000) ** 3 *- 10" #unbalanced parrenthesis ((10..
invalid1_3 = "((a+20* )(10 - c12) // 1000) ** 3 *-10" #closed ) before 10
invalid1_4 = "(a+20* (10 -- c12) // 1000) ** 3 *-10" # -- disallowed operator
invalid2_1 = "(-a bc)"# disallowed Python name
invalid3_1 = "10..25 //-3"#two dots in row
invalid3_2 = "10.25 0 //-3"#no operator between two numbers
invalid_exprs = ["(a+20* (10 - c12) // 1000) ** 3 *- 10",
                 "((a+20* )(10 - c12) // 1000) ** 3 *-10",
                 "(a+20* (10 -- c12) // 1000) ** 3 *-10",
                 "(-a bc)",
                 "10..25 //-3",
                 "10.25 0 //-3"

                 ]
def is_valid_expr(expr: str)->bool :
    return pattern_for_expr.fullmatch(expr) is not None
for exp in valid_exprs:
    print_test(f"{exp} is valid", True, is_valid_expr(exp))
for exp in invalid_exprs:
    print_test(f"{exp} is valid", False, is_valid_expr(exp))
print_results()    