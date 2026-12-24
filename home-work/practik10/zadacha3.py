x = 0

while True:
    a = int(input("Введи число (0 - стоп): "))
    if a == 0:
        break
    if a > x:
        x = a

print(x)
