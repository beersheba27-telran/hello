import re
text = "$10 100 %20 $30 600 700USD"
pattern = r"(?<![%\d])\d+"
print(re.findall(pattern,text))

    
