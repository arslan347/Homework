a = int(input("Сколько предметов можно унести: "))
b = input("Ценности предметов: ")
c = b.split()

d = []
for i in c:
    d.append(int(i))

d.sort(reverse=True)

x = 0
for i in range(a):
    if i < len(d):
        if d[i] > 0:
            x = x + d[i]

print(x)
