import random

a = input("Введи статус заказа (pending/processing/shipped/delivered/cancelled): ")
a = a.lower()

match a:
    case "pending":
        b = "В ожидании"
        c = "Заказ принят, ждёт обработки"
        d = "⏳"
        e = random.randint(1, 3)
    case "processing":
        b = "В обработке"
        c = "Заказ собирается на складе"
        d = "⚙️"
        e = random.randint(2, 5)
    case "shipped":
        b = "Отправлено"
        c = "Заказ передан в доставку"
        d = "🚚"
        e = random.randint(3, 7)
    case "delivered":
        b = "Доставлено"
        c = "Заказ получен"
        d = "✅"
        e = 0
    case "cancelled":
        b = "Отменено"
        c = "Заказ был отменён"
        d = "❌"
        e = 0
    case _:
        b = "Неизвестный статус"
        c = "Такого статуса нет"
        d = "❓"
        e = 0

print("=" * 35)
print(f"  Статус: {b} {d}")
print(f"  Описание: {c}")
print(f"  Время ожидания: {e} дн.")
print("=" * 35)
