from timeit import timeit
from typing import Sequence
from itertools import islice

def my_join(strings: Sequence[str], delim:str = "")->str:
    result = ""
  
    if len(strings):
        result = strings[0]
        for i in range(1, len(strings)):
            result += delim + strings[i]
    return result  

strings = ["a", "b", "c"] 
huge = strings * 1000000
print(my_join(strings))   #abc
print (my_join(strings, "<br>"))  #a<br>b<br>c
print(f"time for join of {len(huge)} strings",\
       timeit(lambda: "".join(huge), number=100))
print(f"time for my_join of {len(huge)} strings",\
       timeit(lambda: my_join(huge), number=100))

