


def recorder(text):

    return "".join("67"[i%2] for i in range(len(str(text))))


print(recorder("asdasd"))