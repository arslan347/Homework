a = int(input("Введи n: "))
b = []

for i in range(a):
    c = input(f"Введи строку {i + 1}: ")
    for j in c:
        b.append(j)

print(b)
