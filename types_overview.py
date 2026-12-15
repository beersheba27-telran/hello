import re
text = "ab ababab abc"
print(re.findall(r"(ab){3}", text))#['ab']
print(re.findall(r"(ab){1}", text))#['ab', 'ab', 'ab', 'ab', 'ab']
