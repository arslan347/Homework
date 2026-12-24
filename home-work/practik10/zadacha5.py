x = 1000

while True:
    print("1. Узнать баланс")
    print("2. Снять 100 руб")
    print("3. Положить 100 руб")
    print("4. Выход")
    a = input("Выбери команду: ")
    if a == "1":
        print(f"Баланс: {x}")
    elif a == "2":
        if x >= 100:
            x = x - 100
            print("Снято")
        else:
            print("Недостаточно средств")
    elif a == "3":
        x = x + 100
        print("Положено")
    elif a == "4":
        print("До свидания")
        break
    else:
        print("Неверная команда")
