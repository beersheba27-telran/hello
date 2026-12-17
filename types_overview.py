import re
expr = "10+20/5*4*2-8"
pattern_number = r"\d+"
pattern_operator = r"[*+/-]"
numbers = re.split(pattern_operator,expr)
operators = re.split(pattern_number, expr)
print("numbers:",numbers)
print("operators:", operators)

    
