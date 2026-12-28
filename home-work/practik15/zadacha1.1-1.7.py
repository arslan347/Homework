a = input("Введи лабиринт из 25 символов: ")

print(a[0:5])
print(a[5:10])
print(a[10:15])
print(a[15:20])
print(a[20:25])

x = a.find("н")
y = x // 5
z = x % 5
print(f"Вход: строка {y}, столбец {z}")

p = a.find("ф")
q = p // 5
r = p % 5
print(f"Выход: строка {q}, столбец {r}")

s = abs(y - q) + abs(z - r)
print(f"Расстояние: {s}")

c = a.count("м")
print("🟡" * c)

l = a.count("л")
v = a.count("з")
hp = 100 - l * 10 - v * 50
if hp < 0:
    hp = 0
h = hp // 10
hh = 10 - h
print("♥" * h + "♡" * hh)

b = a.replace("0", "⬜")
b = b.replace("1", "⬛")
b = b.replace("л", "🔷")
b = b.replace("м", "🟡")
b = b.replace("ф", "🟫")
b = b.replace("з", "🐷")
b = b.replace("н", "⭐")

print(b[0:5])
print(b[5:10])
print(b[10:15])
print(b[15:20])
print(b[20:25])
