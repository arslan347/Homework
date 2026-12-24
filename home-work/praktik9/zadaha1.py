a = input("Введи n: ")
n = int(a)
i = 1

while i <= n:
    if (i >= 5 and i <= 9) or (i >= 17 and i <= 37) or (i >= 78 and i <= 87):
        i = i + 1
        continue
    print(i)
    i = i + 1
