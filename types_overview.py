import re
from functions import ipv4_pattern
text = "DB server - 175.23.67.113, backup server - 175.23.25.70"
print(re.findall(ipv4_pattern(), text)) 
