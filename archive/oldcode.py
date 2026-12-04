bratuha = """"""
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
import re


# получаем строку и разделяем её на символы и слова кладём в список
_DELIMS = "".join([punctuation , "«»„“—… "]) # составляем список символов 
_PATTERN = re.compile(rf"[^{re.escape(_DELIMS)}]+|[{re.escape(_DELIMS)}]") # делаем регулярное выражение из символов и НЕ символов тоесть слов
result = re.findall(_PATTERN, text)


        # while chunk:
            

        # # for number, line in enumerate(file):
        # #     print(number, line, end="")
        # #     print(recorder(line.strip()))
        # #     file2.write(recorder(line.rstrip('\r\n'), place_holder)+ '\n')
        # else:
        #     break
        # print(chunk)
        # print(len(chunk))
        # break


        
text = "Ехал Грека через реку, Видит Грека — в реке рак. Сунул Грека руку в реку, Рак за руку Греку — цап!"
text2 ="6767 67676 67676 6767, 67676 67676 — 6 6767 676. 67676 67676 6767 6 6767, 676 67 6767 67676 — 676!"
text3 ="""4242 42424 42424 4242, 42424 42424 
— 4 4242 424. 42424 42424 4242 4 4242, 424 42 4242 42424 — 424!"""