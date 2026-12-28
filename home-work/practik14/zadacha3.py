a = [[5, -3, 0], [-7, 8, 2], [0, 1, -1]]
b = []

for i in range(3):
    c = []
    for j in range(3):
        if a[i][j] > 0:
            c.append(a[i][j])
    b.append(c)

print(a)
print(b)
