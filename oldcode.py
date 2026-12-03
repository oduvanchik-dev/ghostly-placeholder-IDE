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



# получаем строку и разделяем её на символы и слова кладём в список
_DELIMS = "".join([punctuation , "«»„“—… "]) # составляем список символов 
_PATTERN = re.compile(rf"[^{re.escape(_DELIMS)}]+|[{re.escape(_DELIMS)}]") # делаем регулярное выражение из символов и НЕ символов тоесть слов
result = re.findall(_PATTERN, text)
