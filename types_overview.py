import re
text: str = "Java 126 Python \t 200000 JavaScript 500"
print(re.findall(r"\d+",text)) #['126', '200000', '500']
print([int(token) for token in re.findall(r"\d+",text)]) #[126, 200000, 500]
print(re.findall(r"\d{2}",text))# ['12', '20', '00', '00', '50']
print(re.findall(r"\w{4}", text))#['Java', 'Pyth', '2000', 'Java', 'Scri']
print(re.findall(r"\w+", text))#['Java', '126', 'Python', '200000', 'JavaScript', '500']
print (re.findall(r"\s+", text))#[' ', ' ', ' \t ', ' ', ' ']