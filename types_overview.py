import re
def is_java_name(name:str)->bool:
    pattern = r"[a-zA-Z_][$\w]*|\$[$\w]+"
    return re.fullmatch(pattern, name) is not None

# tests
print(is_java_name("a$2"))#True
print(is_java_name("a__"))#True
print(is_java_name("_a$2"))#True
print(is_java_name("_2"))#True
print(is_java_name("$$"))#True
print(is_java_name("a"))#True
print(is_java_name("$"))#False
print(is_java_name("1ab"))#False
print(is_java_name("a b"))#False


