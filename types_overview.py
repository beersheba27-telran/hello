import re
text = "happy unhappy known unknown bun"
pattern = r"\b(?!un)\w+" # words not begining with un
print(re.findall(pattern, text))

    
