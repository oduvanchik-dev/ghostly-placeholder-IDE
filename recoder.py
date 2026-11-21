import re
from string import punctuation


delimiters = "".join([punctuation , "«»„“—… "])
pattern = re.compile(rf"[^{re.escape(delimiters)}]+|[{re.escape(delimiters)}]")


text = "Ехал Грека через реку, Видит Грека — в реке рак. Сунул Грека руку в реку, Рак за руку Греку — цап!"



result = re.findall(pattern, text)
print(result)

# def recorder(text):
#     textred = []
#     for j in textred:
#         a = ["67"[i%2] for i in range(len(str(j)))]
#     return "".join(a)
#
#
# print(recorder("asdasd"))
