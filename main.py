price = 0

print("=================================")
print("            PIZZA MAKER")
print("=================================")

print("Здравствуйте, вас обслуживает робот по имени Валера")

print("1. Создание своей пиццы")
print("2. Выбор готового рецепта")
print("3. Корзина ")
print("4. Начало готовки")

print("Вводите цифрами")

input_action = int(input())
if input_action == 1:
    print("ВЫБЕРИТЕ РАЗМЕР ПИЦЦЫ")

    print("1. Маленькая")
    print("2. Средняя")
    print("3. Большая ")

    print("Вводите цифрами")
    input_dough = int(input())

    if input_dough == 1:
        price = price + 500
    if input_dough == 2:
        price = price + 1000
    if input_dough == 3:
        price = price + 1500
    else:
        print("Вам же говорили ввоить цифрой только одной и до 3, вам штраф 500 рублей")
        price = price + 500

    print()
    print()
    print()
    print()
    print()

    print("ВЫБЕРИТЕ СОУС")

    print("1. Классический")
    print("2. Сырный")
    print("3. Барбекю ")

    print("Вводите цифрами")
    input_souse = int(input())

    if input_souse == 1:
        price = price + 500
    elif input_souse == 2:
        price = price + 1000
    elif input_souse == 3:
        price = price + 1500
    else:
        print("Вам же говорили ввоить цифрой только одной и до 3, вам штраф 500 рублей ")
        price = price + 500

    print()
    print()
    print()
    print()
    print()

    print("ВЫБЕРИТЕ ДОП. НАЧИНКИ")

    print("1. Халапенье")
    print("2. Больше сыра")
    print("3. Сырные бортики ")

    print("Вводите цифрами, можно несколькими")
    input_dop = input()

    ingredients = list(input_dop)
    
    for i in ingredients:
        if i not in "123":
            print("ОШИБКА! Можно только цифры 1, 2, 3")
            break

    for i in ingredients:
        if i == "1":
            price = price + 500
        elif i == "2":
            price = price + 500
        elif i == "3":
            price = price + 1000
        else:
            print("Вам же говорили ввоить цифрами, вам штраф 500 рублей ")
            price = price + 500







