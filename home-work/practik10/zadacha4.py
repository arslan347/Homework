x = 0

while True:
    a = int(input("Введи цену товара (0 - стоп): "))
    if a == 0:
        break
    if a < 0:
        print("Ошибка цены")
        continue
    x = x + a

if x > 1000:
    x = x - x * 10 / 100

print(f"К оплате: {x}")
