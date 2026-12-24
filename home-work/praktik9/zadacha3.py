a = input("Введи цену: ")
n = int(a)
x = 0

while n > 0:
    if n >= 25:
        n = n - 25
        x = x + 1
    elif n >= 10:
        n = n - 10
        x = x + 1
    elif n >= 5:
        n = n - 5
        x = x + 1
    else:
        n = n - 1
        x = x + 1

print(x)
