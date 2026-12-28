import random

a = []
for i in range(3):
    b = []
    for j in range(4):
        b.append(random.randint(1, 50))
    a.append(b)

print(a)

x = a[0][0]
y = 0
z = 0

for i in range(3):
    for j in range(4):
        if a[i][j] > x:
            x = a[i][j]
            y = i
            z = j

print(x)
print(y, z)
