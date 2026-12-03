from itertools import batched
string: str = "123456789abc"
groups = list(batched(string, 5))
print(groups) #[('1', '2', '3', '4', '5'), ('6', '7', '8', '9', 'a'), ('b', 'c')]
substrings = ["".join(g) for g in groups]
print (substrings) #['12345', '6789a', 'bc']

