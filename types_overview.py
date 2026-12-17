import re
text = "$10 100 %20 $30 600 700USD"
pattern = r"(?<=\$)\d+|\d+(?=USD)"
print(re.findall(pattern,text))

    
