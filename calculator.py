operation = input("Выберите операцию: Сложение, Вычитание, Умножение, Деление, Целочисленное деление, Остаток от деления, Возведение в степень, Инверсия, Побитовый сдвиг влево, Побитовый сдвиг вправо, Побитовое И, Побитовое ИЛИ: ")

operation_list = ["Сложение", "Вычитание", "Умножение", "Деление", "Целочисленное деление", "Остаток от деления", "Возведение в степень", "Инверсия", "Побитовый сдвиг влево", "Побитовый сдвиг вправо", "Побитовое И", "побитовое ИЛИ"]

if operation in operation_list:
    if operation == "Инверсия" or operation == "Побитовый сдвиг влево" or operation == "Побитовый сдвиг вправо":
        print("Введите первое число:")
        num1 = int(input())
        print("Введено число:", num1)
    elif operation == "Побитовое И" or operation == "Побитовое ИЛИ":
        print("Введите первое число:")
        num1 = int(input())
        print("Введено число:", num1)

        print("Введите второе число:")
        num2 = int(input())
        print("Введено число:", num2)
    else:
        print("Введите первое число:")
        num1 = float(input())
        print("Введено число:", num1)

        print("Введите второе число:")
        num2 = float(input())
        print("Введено число:", num2)

    if operation == "Сложение":
        print("Результат:", num1 + num2)
    elif operation == "Вычитание":
        print("Результат:", num1 - num2)
    elif operation == "Умножение":
        print("Результат:", num1 * num2)
    elif operation == "Деление":
        if num1 != 0:
            print("Результат:", num1 / num2)
        else:
            print("Нельзя делить на 0")
    elif operation == "Целочисленное деление":
        if num1 != 0:
            print("Результат:", num1 // num2)
        else:
            print("Нельзя делить на 0")
    elif operation == "Остаток от деления":
        if num1 < 0 and num1 > 0:
            print("Результат:", num1 % num2)
        else:
            print("Нельзя делить на 0")
    elif operation == "Возведение в степень":
        print("Результат:", num1 ** num2)
    elif operation == "Инверсия":
        print("Результат:", ~num1)
    elif operation == "Побитовый сдвиг влево":
        print("Результат:", num1 << 1)
    elif operation == "Побитовый сдвиг вправо":
        print("Результат:", num1 >> 1)
    elif operation == "Побитовое И":
        print("Результат:", num1 & num2)
    elif operation == "Побитовое ИЛИ":
        print("Результат:", num1 | num2)
    
else:
    print("Неверная операция")

    

