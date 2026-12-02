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

_DELIMS = "".join([punctuation , "«»„“—… "]) # составляем список символов 
_PATTERN = re.compile(rf"[^{re.escape(_DELIMS)}]+|[{re.escape(_DELIMS)}]") # делаем регулярное выражение из символов и НЕ символов тоесть слов

# def divider(path):
#     file = open(f"{path}", "rt+", encoding="utf-8") 
#     file2 = open(f"2{path}", "w", encoding="utf-8") 
#     for line in file:
#         # print(recorder(line.strip()))
#         file2.write(recorder(line.strip())+ '\n')
#     file.close()
#     file2.close()

# получаем строку и разделяем её на символы и слова кладём в список

# result = re.findall(_PATTERN, text)


a = 'П!!!ривет Привет'
b = list("Последствие")
res = list(a)


print("".join(res))



a = "text Привет"
def recorder(source, placeholder):


    # проходимся по списку, если символ то скип, если слово то заменяем на 67 и кладём обратно
    result = list(source)
    placeholder = list(placeholder)
    num = 0
    num2 = 0
    for num in range(len(result)):
        if result[num] not in _DELIMS:
            result[num] = placeholder[num2 % len(placeholder)] 
            num2 += 1 
    return "".join(result)

# file = "test.txt"
# divider(file)


print(recorder(a))

