import re
expr = "10+20/5*4*2-8"
pattern_number = r"\d+"
pattern_operator = r"[*+/-]"

expr_X = re.sub(pattern_number, "X", expr)
print(expr_X)
expr_float = re.sub(pattern_number, lambda m: f"{m.group()}.0", expr )
print(expr_float)
    
