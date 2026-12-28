import random

a = []
for i in range(3):
    b = []
    for j in range(4):
        b.append(random.randint(1, 10))
    a.append(b)

print(a)

x = int(input("Введи число для поиска: "))

for i in range(3):
    for j in range(4):
        if a[i][j] == x:
            print(i, j)
