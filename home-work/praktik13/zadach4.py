a = input("Введи IP: ")
b = a.split(".")
c = 0

if len(b) == 4:
    for i in b:
        d = int(i)
        if d >= 0 and d <= 255:
            c = c + 1

if c == 4:
    print("ДА")
else:
    print("НЕТ")
