number_d: int = 10
number_b: int = 0b1010
number_o: int = 0o12
number_x: int = 0xa
print(number_d is number_b)#True
print(number_d is number_o)#True
print(number_x is number_d)#True
print(bin(number_d))#0b1010
print(f"{number_d:#b}")#0b1010
number_long:int = 0x2e72f1d
print(bin(number_long))