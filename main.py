def first_task():
    number = input()
    print(len(number))


def second_task():
    for i in range(1, 101):
        if i % 2 == 0:
            print(i)

def third_task():
    questions = [
        "ФИО",
        "Город",
        "Любимое блюдо",
        "Цвет телефона",
        "Название любимой книги",
    ]

    with open("text.txt", "w", encoding="utf-8") as file:
        for question in questions:
            answer = input(f"{question}:")
            file.write(answer + "\n")


def fourth_task():
    n = int(input())

    with open("text.txt", "r", encoding="utf-8") as input_file, open("cipher_text.txt", "w", encoding="utf-8") as output_file:
        for line in input_file:
            cipher_line = ""
            for ch in line.strip():
                cipher_line += chr(ord(ch) + n,)
            output_file.write(cipher_line + "\n")

def fifth_task():
    numbers = [-1, 2, -3, 4, 5, 11]
    summ = 0
    for num in numbers:
        if num > 0 and num < 10:
            summ += num
    print(summ)

def sixth_task():
    numbers = [1.456, 2.125, 3.32, 4.1, 5.34]
    for i in range(0, len(numbers)):
        numbers[i] = round(numbers[i], 1)
    print(numbers)

if __name__ == "__main__":
    first_task()
    # second_task()
    # third_task()
    # fourth_task()
    # fifth_task()
    # sixth_task()