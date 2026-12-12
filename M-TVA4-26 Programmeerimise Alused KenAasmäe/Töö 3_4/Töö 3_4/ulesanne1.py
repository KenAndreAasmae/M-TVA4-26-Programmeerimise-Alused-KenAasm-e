kuusk = [
    "   /V\\   ",
    "  / V \\  ",
    " / V V \\ ",
    "/VV V VV\\",
]

n = int(input("Mitu kuuske joonistada (1-9)? "))
while n < 1 or n > 9:
    n = int(input("Arv peab olema vahemikus 1 kuni 9. Proovi uuesti: "))

for rida in kuusk:
    for i in range(n):
        print(rida, end=" ")
    print()
