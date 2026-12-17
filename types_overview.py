import re
password_valid = "1234.Com"
password_invalid1 = "12345.com"
password_invalid2 = "12345Com"
password_invalid3 = "1Aa&2"
pattern = r"(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[*.&?-])[\w*.&?-]{8,}" 
print(re.fullmatch(pattern,password_valid) is not None) #True
print(re.fullmatch(pattern,password_invalid1) is not None) #False
print(re.fullmatch(pattern,password_invalid2) is not None) #False
print(re.fullmatch(pattern,password_invalid3) is not None) #False

    
