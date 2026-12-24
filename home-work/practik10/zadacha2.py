while True:
    a = int(input("Первое число: "))
    break

while True:
    b = int(input("Второе число: "))
    if b <= a:
        print("Ошибка, введи второе число заново")
        continue
    break

while True:
    c = int(input("Третье число: "))
    if c <= b:
        print("Ошибка, введи третье число заново")
        continue
    break

print("Последовательность принята")
