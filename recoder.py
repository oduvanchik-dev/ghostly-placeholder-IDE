import re
from string import punctuation

text = "Ехал Грека через реку, Видит Грека — в реке рак. Сунул Грека руку в реку, Рак за руку Греку — цап!"
text2 ="6767 67676 67676 6767, 67676 67676 — 6 6767 676. 67676 67676 6767 6 6767, 676 67 6767 67676 — 676!"
text3 ="""4242 42424 42424 4242, 42424 42424 
— 4 4242 424. 42424 42424 4242 4 4242, 424 42 4242 42424 — 424!"""

_DELIMS = "".join([punctuation , "«»„“—… \n"]) # составляем список символов 
num2 = 0
place_holder = "Им "
num = len(place_holder)
def divider(path):
    file = open(f"{path}", "rt+", encoding="utf-8") 
    file2 = open(f"2{path}", "w", encoding="utf-8") 

    while True:
        chunk = file.read(num)
        if not chunk:
            break
        file2.write(recorder(chunk, place_holder))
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
    file.close()
    file2.close()
    print("Done")

a = "text Привет"
    # проходимся по списку, если символ то скип, если слово то заменяем на символ из placeholder и кладём обратно
def recorder(source, placeholder: str):
    result = list(source)
    placeholder = list(str(placeholder))
    global num2
    for num in range(len(result)):
        if result[num] not in _DELIMS:
            result[num] = placeholder[num2 % len(placeholder)] 

            num2 += 1 
    return "".join(result)

file = "test.txt"
divider(file)


# print(recorder(text, "67"))

