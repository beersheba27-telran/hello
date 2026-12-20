import re
# helper functions
def __open_parentheses_spaces()->str:
    """
    pattern for open parentheses and spaces
    before, after and between parentheses there may be spaces
    """
    return r"(?:[\s(]*)"
def __close_parentheses_spaces()->str:
    """
        pattern for close parentheses and spaces
        before, after and between parentheses there may be spaces
        """
    return r"(?:[\s)]*)"

def __python_name()->str:
    """
    returns regex pattern for Python name
    """
    return r"[A-Za-z_]\w*"
def operator_pattern()->str:
    """
    returns regex-pattern for Python operators

    """
    return r"(?:(?<!\*)\*{1,2}(?!\*)|(?<!/)/{1,2}(?!/)|[+%-])"
def __python_number()->str:
    """
    returns regex pattern for Python number
    """
    return r"\d+(?:\.\d+)?"
def operand_pattern() -> str:
    py_name = __python_name()
    number = __python_number()
    open = __open_parentheses_spaces()
    close = __close_parentheses_spaces()
    result = rf"(?:{open}-?(?:{py_name}|{number}){close})"
    return result
def are_parentheses_balanced(expr: str)->bool:
    count = 0
    char: str = ''
    expr_length = len(expr)
    i = 0
    while i < expr_length and count >= 0:
        char = expr[i]
        if char == '(' : 
            count += 1
        elif char == ')':
            count -= 1
        i += 1
    return count == 0    
def expr_pattern() -> str:
    operand = operand_pattern()
    operator = operator_pattern()
    return rf"{operand}(?:{operator}{operand})*"
#global patterns
pattern_for_expr = re.compile(expr_pattern())
pattern_for_operands_delim = re.compile(rf"(?<=\w){operator_pattern()}")
pattern_for_operators_delim = re.compile(rf"(?<![\w]){operand_pattern()}")
pattern_for_removing_spaces_parentheses = re.compile(r"[\s()]+")
##################################################
# Main function of the HW #16
def validate_expr(expr:str)->tuple[str, list[str], list[str]]|None:
    """
    'expr' - string with arithmetic Python expression (no function calls inside an expression)
    may contain - operands, operators, parrentheses, spaces
    operands - either number ( like 10, -20, 10.2, -25.4, etc.)
      or Python name (like count, flag, mode123, etc. )
    returns - if expression is a valid one, tuple with following:
    - an initial expression but with neither spaces nor parrenthesses
    - list of operands in the expression order (before getting operands spaces and parrentheses should be removed)
    - list of operators in the expression order (the first and the las elements are empty strings)
    Validation should be performed in two steps:
    1. By iterating all characters of an input string there should be validated 
    balancing of the parrentheses, each opened parrenthesis '(' should have the closed on ')'
    2. Validating expression against regex taking into consideration the following
     - only allowed operands (number  or Python name)
     - only allowed operators (+,-,*,/, //, **, %)
     - open parrenthesses may reside only before operand
     - close parrenthesses may reside only after operand
     - sign '-' should be linked part of operand with no a space
     - an operator may reside only between two operands
    """
    result: tuple[str, list[str], list[str]]|None = None
    if are_parentheses_balanced(expr) and pattern_for_expr.fullmatch(expr) is not None:
        expr = pattern_for_removing_spaces_parentheses.sub("",expr)
        operands = pattern_for_operands_delim.split(expr)
        operators = pattern_for_operators_delim.split(expr)
        result = (expr, operands, operators)
    return result
######################################################