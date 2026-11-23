import re
from string import punctuation

text = "Ехал Грека через реку, Видит Грека — в реке рак. Сунул Грека руку в реку, Рак за руку Греку — цап!"
text2 ="6767 67676 67676 6767, 67676 67676 — 6 6767 676. 67676 67676 6767 6 6767, 676 67 6767 67676 — 676!"
text3 ="""4242 42424 42424 4242, 42424 42424 
— 4 4242 424. 42424 42424 4242 4 4242, 424 42 4242 42424 — 424!"""

# # int('1110', 2)  = 
# name = "name"
# print(f"{name:16} a")


# file = open("test.txt", )
# f = open('test.txt', "rt+", encoding='utf-8')
# for line in f:
#     print(line)
    # print(repr(line.strip()))
    # print(repr(line))
# print(f.read())



def divider(path):
    file = open(f"{path}", "rt+", encoding='utf-8') 
    file2 = open(f"2{path}", "w", encoding='utf-8') 
    for line in file:
        # print(recorder(line.strip()))
        file2.write(recorder(line.strip())+ '\n')


    file.close()
    file2.close()

a = "text"
a = a.replace()
def recorder(text):
    # получаем строку и разделяем её на символы и слова кладём в список
    delimiters = "".join([punctuation , "«»„“—… "])
    pattern = re.compile(rf"[^{re.escape(delimiters)}]+|[{re.escape(delimiters)}]")
    result = re.findall(pattern, text)

    # проходимся по списку, если символ то скип, если слово то заменяем на 67 и кладём обратно
    for j in range(len(result)):
        if result[j].isalnum():

            result[j] = "".join(["42"[i%2] for i in range(len(result[j]))])
    return "".join(result)

file = "test.txt"
divider(file)


# print(recorder(text3))

# a = list("42")
# b = list("ab2222c")
# for i in range(len(b)):
#     for j in a:
#         print(j)
#         b[i] = a
#         break
#     print(b)
# a = "".join(a)
# print(b)
