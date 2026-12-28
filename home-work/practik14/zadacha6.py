a = input("Введи цены: ")
b = a.split()

c = []
for i in b:
    c.append(int(i))

d = c.copy()
d.sort()

e = c.copy()
e.sort(reverse=True)

f = c.copy()

g = c.copy()
g.reverse()

print(f"Сортировка по возрастанию: {d}")
print(f"Сортировка по убыванию: {e}")
print(f"Оригинальный порядок (от старых к новым): {f}")
print(f"Обратный порядок (от новых к старым): {g}")
