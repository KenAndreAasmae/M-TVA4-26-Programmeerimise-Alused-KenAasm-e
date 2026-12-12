arv = int(input("Sisesta naturaalarv: "))
while arv < 1:
    arv = int(input("Naturaalarv peab olema positiivne. Proovi uuesti: "))

paaris = 0
paaritu = 0
while arv > 0:
    number = arv % 10
    if number % 2 == 0:
        paaris = paaris + 1
    else:
        paaritu = paaritu + 1
    arv = arv // 10

print("Paarisnumbreid on", paaris, "ja paarituid numbreid on", paaritu)
