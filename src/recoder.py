from pathlib import Path
from string import punctuation

_DELIMS = punctuation + "«»„“—… \n"  # символы-разделители: пунктуация, пробел, перевод строки

place_holder = "Братуха".strip()
ROOT = Path(__file__).resolve().parent.parent


# читаем файл чанками, заменяем слова и пишем результат в файл с префиксом "2"
def divider(path):
    file = open(path, "r", encoding="utf-8")
    file2 = open(path.with_name(f"2{path.name}"), "w", encoding="utf-8")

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


# если символ является разделителем — пропускаем, если буква/цифра — заменяем на символ из placeholder
def recorder(source: str, placeholder: str, number: int):
    result = list(source)
    placeholder = list(str(placeholder))
    for num in range(len(result)):
        if result[num] not in _DELIMS:
            result[num] = placeholder[number % len(placeholder)]
            number += 1
    return "".join(result), number


def main():
    divider(ROOT / "tests" / "test.txt")


if __name__ == "__main__":
    main()
