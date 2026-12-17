import re
text1 = "I like Python\nPython is a good PL"
print(re.findall(r"^Python", text1)) #[]
print(re.findall(r"^Python", text1, re.MULTILINE)) #['Python']
text2 = "Python is a good PL"
print(re.findall(r"Python$", text2)) #[]
print(re.findall(r"Python$", text1, re.MULTILINE)) #['Python']
