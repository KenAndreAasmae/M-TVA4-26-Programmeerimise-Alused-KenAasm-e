import random

n = random.randint(5, 20)
print("Genereerin", n, "juhuslikku arvu:")

positiivseid = 0
for i in range(n):
    arv = random.randint(-100, 100)
    print(arv, end=" ")
    if arv > 0:
        positiivseid = positiivseid + 1
print()

print("Positiivseid arve oli", positiivseid)
