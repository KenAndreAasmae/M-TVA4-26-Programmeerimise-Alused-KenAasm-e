r = int(input("Sisesta arv R: "))

korrutis = 1
for arv in range(2, r + 1, 2):
    korrutis = korrutis * arv

print("Paarisarvude korrutis vahemikus 0 kuni", r, "on", korrutis)
