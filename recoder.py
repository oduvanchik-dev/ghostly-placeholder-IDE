import re
from string import punctuation





text = "Ехал Грека через реку, Видит Грека — в реке рак. Сунул Грека руку в реку, Рак за руку Греку — цап!"
text2 ="6767 67676 67676 6767, 67676 67676 — 6 6767 676. 67676 67676 6767 6 6767, 676 67 6767 67676 — 676!"
text3 ="4242 42424 42424 4242, 42424 42424 — 4 4242 424. 42424 42424 4242 4 4242, 424 42 4242 42424 — 424!"



def recorder(text):
    delimiters = "".join([punctuation , "«»„“—… "])
    pattern = re.compile(rf"[^{re.escape(delimiters)}]+|[{re.escape(delimiters)}]")
    result = re.findall(pattern, text)
    for j in range(len(result)):

        if result[j].isalnum():
            result[j] = "".join(["67"[i%2] for i in range(len(str(result[j])))])
    return "".join(result)

print(recorder(text))
