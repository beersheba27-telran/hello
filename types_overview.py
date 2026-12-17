import re
html = "<body><h1>...</h1><ol><li>...</li><li>...</li><li>...</li></ol></body>"
tags_pattern = r"<[^/]+?>" #only open tags with lazy capturing
print(re.findall(tags_pattern, html))

    
