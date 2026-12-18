def __open_parentheses_spaces()->str:
    """
    pattern for open parentheses and spaces
    before, after and between parentheses there may be spaces
    """
    return r"(?:(?:\s*\(*)+\s*)"
def __close_parentheses_spaces()->str:
    """
        pattern for close parentheses and spaces
        before, after and between parentheses there may be spaces
        """
    return r"(?:(?:\s*\)*)+\s*)"

def __python_name()->str:
    """
    returns regex pattern for Python name
    """
    return r"[A-Za-z_]\w*"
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
    result = rf"(?:{open}-?(?:(?:{py_name})|(?:{number})){close})"
    return result
    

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
    return ('', [], [])