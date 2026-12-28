def bubble(a):
    x = len(a)
    while True:
        y = 0
        for i in range(x - 1):
            if a[i] > a[i + 1]:
                temp = a[i]
                a[i] = a[i + 1]
                a[i + 1] = temp
                y = 1
        if y == 0:
            break
    return a

b = [5, 3, 8, 1, 9, 2]
print(bubble(b))
