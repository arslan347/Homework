a = input("Введи n: ")
b = int(a)
x = 0

for i in range(1, b + 1):
    if i % 2 == 0:
        x = x - i
    else:
        x = x + i

print(x)
