import re
def is_python_name(name: str)->bool:
    pattern: str = r"[a-zA-Z_]\w*"
    return re.fullmatch(pattern, name) is not None

print(is_python_name("abcS_123"))#True
print(is_python_name("123_abcS"))#False

   
