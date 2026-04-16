numbers = [1, 2, 3, 4, 5]

try:
    ans = int(input("Введите число: "))

    if ans in numbers:
        print(f"Список:{numbers} ваше число {ans} \nПоздравляю, Вы угадали число!")
    else:
        print(f"Список:{numbers} ваше число {ans} \nНет такого числа!")

except ValueError:
    print("Ошибка: нужно вводить только число!")