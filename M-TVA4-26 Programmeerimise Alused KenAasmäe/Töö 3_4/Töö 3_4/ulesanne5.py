a = int(input("Sisesta vahemiku algus A: "))
b = int(input("Sisesta vahemiku lõpp B: "))

if a > b:
    a, b = b, a

summa = 0
for arv in range(a, b + 1):
    summa = summa + arv

print("Arvude summa vahemikus", a, "kuni", b, "on", summa)
