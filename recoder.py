from string import punctuation

_DELIMS = punctuation + "«»„“—… \n" # составляем список символов 

place_holder = "42".strip()

# открываем файл, берём чанки из файла 1, перезаписываем и ложим в файл 2
def divider(path):
    file = open(f"{path}", "r", encoding="utf-8") 
    file2 = open(f"2{path}", "w", encoding="utf-8") 
    
    length = len(place_holder)
    number = 0
    while True:
        chunk = file.read(length)

        if not chunk:
            break
        
        result, number = recorder(chunk, place_holder, number)
        file2.write(result)

    file.close()
    file2.close()
    print("Done")


    # проходимся по списку, если символ то скип, если слово то заменяем на символ из placeholder и кладём обратно
def recorder(source, placeholder: str, number):
    result = list(source)
    placeholder = list(str(placeholder))
    for num in range(len(result)):
        if result[num] not in _DELIMS:
            result[num] = placeholder[number % len(placeholder)] 

            number += 1 
    return "".join(result), number

file = "test.txt"
divider(file)



