import random

a = []
for i in range(3):
    b = []
    for j in range(4):
        b.append(random.randint(1, 20))
    a.append(b)

print(a)

x = 0
y = 0
z = 0
maxsum = 0

for i in range(3):
    temp = 0
    for j in range(4):
        temp = temp + a[i][j]
        x = x + a[i][j]
    print(f"Сумма строки {i}: {temp}")
    if temp > maxsum:
        maxsum = temp
        z = i

print(f"Общая сумма: {x}")
print(f"Строка с максимальной суммой: {z}")
