import re
text = "cat category concatination"
print(re.findall(r"cat|dog", text)) #cat cat cat
print(re.findall(r"\bcat\b|\bdog\b", text)) #cat