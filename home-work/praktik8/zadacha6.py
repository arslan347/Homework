import random

a = random.randint(1, 10)
b = 0
res = 0

for i in range(3):
    c = int(input(f"Попытка {i + 1}. Введи число от 1 до 10: "))
    if c == a:
        print("Угадали! 🎉")
        res = 1
        break
    elif c < a:
        print("Неверно, число больше ⬆️")
    else:
        print("Неверно, число меньше ⬇️")

if res == 0:
    print(f"Не угадал. Было число {a} ")
