a = input("Стартовое количество m: ")
b = input("Прирост p (%): ")
c = input("Дней n: ")

m = int(a)
p = int(b)
n = int(c)
temp = m

for i in range(1, n + 1):
    print(f"{i} {temp}")
    temp = temp + temp * p / 100
