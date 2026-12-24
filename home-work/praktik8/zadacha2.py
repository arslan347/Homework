a = 0

for i in range(10):
    b = int(input(f"Введи число {i + 1}: "))
    if b % 2 != 0:
        a = 1

if a == 0:
    print("YES")
else:
    print("NO")
