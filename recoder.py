import re
from string import punctuation

punctuation += "«»„“—…"
text = """
Ехал Грека через реку,
Видит Грека — в реке рак.
Сунул Грека руку в реку,
Рак за руку Греку — цап!
"""

result = re.split(punctuation, text)

# table = str.maketrans()
print(result)

# def recorder(text):
#     textred = []
#     for j in textred:
#         a = ["67"[i%2] for i in range(len(str(j)))]
#     return "".join(a)
#
#
# print(recorder("asdasd"))

# txt = "Hello Sam!"
#
# mytable = str.maketrans("S", "P")
#
# print(txt.translate(mytable))
