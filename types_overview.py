import re
exprs = ["10+20/5*4*2-8"]*10
pattern_number = re.compile(r"\d+")
exprs_float =\
 [pattern_number.sub(lambda m: f"{m.group()}.0", expr) for expr in exprs ]

print(exprs_float[-1])

    
