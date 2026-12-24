COFFEE = 120
TEA = 80
JUICE = 100
WATER = 50
LEMONADE = 90

a = input("Выбери напиток (1-5 или название): ").lower()

match a:
    case "1" | "кофе" | "coffee":
        b = "Кофе ☕"
        c = COFFEE
    case "2" | "чай" | "tea":
        b = "Чай 🍵"
        c = TEA
    case "3" | "сок" | "juice":
        b = "Сок 🧃"
        c = JUICE
    case "4" | "вода" | "water":
        b = "Вода 💧"
        c = WATER
    case "5" | "лимонад" | "lemonade":
        b = "Лимонад 🥤"
        c = LEMONADE
    case _:
        b = "Неизвестный напиток"
        c = 0

d = input("Сколько порций? ")
try:
    e = int(d)
except:
    e = 0

f = input("Есть код скидки? (да/нет): ").lower()

match f:
    case "да" | "yes":
        g = input("Введи код скидки: ")
        match g:
            case "SALE10":
                h = 10
            case "SALE20":
                h = 20
            case _:
                h = 0
    case _:
        h = 0

if e == 1:
    i = "порция"
elif e >= 2 and e <= 4:
    i = "порции"
else:
    i = "порций"

j = c * e
k = j - j * h / 100

print("=" * 35)
print(f"  Напиток: {b}")
print(f"  Цена: {c} руб.")
print(f"  Количество: {e} {i}")
print(f"  Сумма: {j} руб.")
if h > 0:
    print(f"  Скидка: {h}%")
print(f"  К оплате: {k} руб.")
print("=" * 35)
