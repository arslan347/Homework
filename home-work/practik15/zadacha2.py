a = input("Введи растения: ")
b = a.split(", ")
print("Растения на ферме:")
for i in b:
    print(i)

c = input("Введи гибриды: ")
d = input("Введи два растения через пробел: ")
e = d.split()

f = c.split(";")
found = 0
hybrid = ""

for i in f:
    if i != "":
        g = i.split("=")
        h = g[0].split("+")
        if len(h) == 2:
            if (h[0] == e[0] and h[1] == e[1]) or (h[0] == e[1] and h[1] == e[0]):
                found = 1
                hybrid = g[1]

if found == 1:
    print(f"Получен гибрид: {hybrid}")
else:
    print("Эти растения нельзя скрестить")

n1 = input("Название 1: ")
c1 = input("Цвет размер рост 1: ").split()
n2 = input("Название 2: ")
c2 = input("Цвет размер рост 2: ").split()

if n1 < n2:
    color = c1[0]
elif n2 < n1:
    color = c2[0]
else:
    color = c1[0]

sizes = ["малый", "средний", "крупный"]
if c1[1] == c2[1]:
    size = c1[1]
else:
    i1 = sizes.index(c1[1])
    i2 = sizes.index(c2[1])
    if i1 < i2:
        size = c1[1] + "/" + c2[1]
    else:
        size = c2[1] + "/" + c1[1]

speeds = ["медленный", "средний", "быстрый"]
if speeds.index(c1[2]) < speeds.index(c2[2]):
    speed = c1[2]
else:
    speed = c2[2]

print(f"Цвет гибрида: {color}")
print(f"Размер гибрида: {size}")
print(f"Скорость роста: {speed}")
