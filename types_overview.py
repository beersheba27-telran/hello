hello: str = "hello"
hello_1: str = hello
print(hello is hello_1)#True
hello += "abc"
print(hello is hello_1)#False
stars: str = "**" * 20
print(stars) # 40 asterics 
numbers = [1,2,3,4,56]
print("<br>".join([str(num) for num in numbers]))
# print(hello_1.index("2")) ValueError
print(hello_1.index("l")) #2
