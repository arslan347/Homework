a = input("Введи n: ")
n = int(a)
x = 0
y = 0

for i in range(n):
    b = int(input(f"Число {i + 1}: "))
    if b > x:
        y = x
        x = b
    elif b > y:
        y = b

print(x)
print(y)
