a = input("Введи число: ")
n = int(a)
last = n % 10

c3 = 0
clast = 0
ceven = 0
s5 = 0
p7 = 1
c05 = 0

while n > 0:
    d = n % 10
    if d == 3:
        c3 = c3 + 1
    if d == last:
        clast = clast + 1
    if d % 2 == 0:
        ceven = ceven + 1
    if d > 5:
        s5 = s5 + d
    if d > 7:
        p7 = p7 * d
    if d == 0 or d == 5:
        c05 = c05 + 1
    n = n // 10

print(c3)
print(clast)
print(ceven)
print(s5)
print(p7)
print(c05)
