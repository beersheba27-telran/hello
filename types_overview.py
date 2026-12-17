import re
from functions import ipv4_pattern
pattern = ipv4_pattern()
text = "DB server - 175.23.67.113, backup server - 175.23.25.70"
match = re.search(pattern, text)
if match is not None:
    print(f"first IP address: {match.group(0)};\n \
   all octets: {match.groups()};\n\
   start,end positions in the text: {match.span()}")
    
