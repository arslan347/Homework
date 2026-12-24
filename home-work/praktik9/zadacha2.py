a = ""
b = ""
c = 0
x = 0
y = 0

while a != "Александра" or b != "Левон":
    a = input()
    c = c + 1
    if a == "Александра":
        x = c
        a = ""
    if a == "Левон":
        y = c
        b = "Левон"

res = y - x - 1
print(res)
