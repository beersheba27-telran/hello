import re
from typing import Any
from functions import ipv4_pattern
def print_match_info(match: Any)->None:
    print(f"IP address: {match.group(0)};\n \
   all octets: {match.groups()};\n\
   start,end positions in the text: {match.span()}")
pattern = ipv4_pattern()
text = "DB server - 175.23.67.113, backup server - 175.23.25.70"
matches = [match for match in re.finditer(pattern, text)]
for match in matches:
    print_match_info(match)

    
