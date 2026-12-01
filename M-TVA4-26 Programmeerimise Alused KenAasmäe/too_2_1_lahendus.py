# Töö 2.1 – tingimuslaused

import random
from datetime import date

# 1. JUKU
# a) Küsime nime. Kui nimi on Juku (suur- või väiketähtedega), läheme kinno.
#    Kui nimi on kirjutatud ainult suurtähtedega, lisame märkuse.
print("\n--- 1. Juku ---")
nimi = input("Mis on sinu nimi? ").strip()

if nimi.lower() == "juku":
    # isupper() on True, kui kõik tähed on suured (nt "JUKU")
    if nimi.isupper():
        print("Ära karju, Juku!")
    print("Lähme Jukuga kinno!")

    # b) Juku läheb kinno – küsime vanust ja valime pileti
    vanus_tekst = input("Kui vana sa oled? ").strip()

    # lstrip("-") lubab ka miinusmärgi, et saaksime öelda "vigased andmed"
    if vanus_tekst.lstrip("-").isdigit():
        vanus = int(vanus_tekst)
        if vanus < 0 or vanus > 100:
            print("Vigased andmed – selline vanus ei ole võimalik.")
        elif vanus < 6:
            print("Sinu pilet on tasuta.")
        elif vanus <= 14:
            print("Sulle sobib lastepilet.")
        elif vanus <= 65:
            print("Sulle sobib täispilet.")
        else:
            print("Sulle sobib sooduspilet.")
    else:
        print("Viga: vanus peab olema täisarv.")
else:
    print(f"{nimi}, täna me kinno ei lähe.")


# 2. PINGINAABRID
# Reegel: pinginaabrid on need, kelle nimi algab sama tähega.
print("\n--- 2. Pinginaabrid ---")
nimi1 = input("Sisesta esimene nimi: ").strip()
nimi2 = input("Sisesta teine nimi: ").strip()

# isalpha() kontrollib, et nimes oleks ainult tähed (mitte numbrid/märgid)
if nimi1.isalpha() and nimi2.isalpha():
    nimi1 = nimi1.capitalize()
    nimi2 = nimi2.capitalize()
    if nimi1[0] == nimi2[0]:
        print(f"{nimi1} ja {nimi2} on täna pinginaabrid.")
    else:
        print(f"{nimi1} ja {nimi2} ei ole täna pinginaabrid.")
else:
    print("Viga: nimed tohivad sisaldada ainult tähti.")


# 3. REMONT
print("\n--- 3. Remont ---")
try:
    laius = float(input("Sisesta toa laius (m): "))
    pikkus = float(input("Sisesta toa pikkus (m): "))

    if laius <= 0 or pikkus <= 0:
        print("Viga: mõõdud peavad olema positiivsed.")
    else:
        pindala = laius * pikkus
        print(f"Põranda pindala on {round(pindala, 2)} m².")

        # lower() – sobib nii "jah", "JAH" kui ka "Jah"
        remont = input("Kas soovid remonti teha? (jah/ei) ").strip().lower()
        if remont == "jah":
            m2_hind = float(input("Kui palju maksab materjal ühe m² kohta (€)? "))
            materjali_hind = pindala * m2_hind
            print(f"Põranda vahetamise materjali hind on {round(materjali_hind, 2)} €.")

            # Lisaküsimus: kas teeb ise või palkab professionaali
            pro = input("Kas kasutad professionaali abi? (jah/ei) ").strip().lower()
            if pro == "jah":
                too_hind = float(input("Kui palju maksab töö ühe m² kohta (€)? "))
                kokku = materjali_hind + pindala * too_hind
                print(f"Remont koos tööga maksab kokku {round(kokku, 2)} €.")
            else:
                print(f"Teed ise – remont maksab kokku {round(materjali_hind, 2)} €.")
        else:
            print("Selge, remonti ei tee.")
except ValueError:
    print("Viga: palun sisesta arv (nt 3.5).")


# 4. ALLAHINDLUS
# Üle 700 € maksvale tootele 30% soodustus.
print("\n--- 4. Allahindlus ---")
try:
    hind = float(input("Sisesta toote algne hind (€): "))
    if hind < 0:
        print("Viga: hind ei saa olla negatiivne.")
    else:
        if hind > 700:
            hind = hind * 0.7
        print(f"Toote lõplik hind on {hind:.2f} €.")
except ValueError:
    print("Viga: hind peab olema arv.")


# 5. TEMPERATUUR
# Soovitatav toatemperatuur on üle 18 kraadi.
print("\n--- 5. Temperatuur ---")
try:
    temp = float(input("Sisesta toatemperatuur (°C): "))
    if temp > 18:
        print("Temperatuur on üle 18 kraadi – see sobib toatemperatuuriks.")
    else:
        print("Temperatuur ei ole üle 18 kraadi – toas on liiga jahe.")
except ValueError:
    print("Viga: temperatuur peab olema arv (nt -3.5 või 21).")


# 6. PIKKUS
# Piirid: alla 160 cm – lühike, 160–180 cm – keskmine, üle 180 cm – pikk
print("\n--- 6. Pikkus ---")
try:
    pikkus_cm = float(input("Sisesta oma pikkus sentimeetrites: "))
    if pikkus_cm <= 0:
        print("Viga: pikkus peab olema positiivne.")
    elif pikkus_cm < 160:
        print("Sa oled lühike.")
    elif pikkus_cm <= 180:
        print("Sa oled keskmise pikkusega.")
    else:
        print("Sa oled pikk.")
except ValueError:
    print("Viga: pikkus peab olema arv.")


# 7. PIKKUS JA SUGU
# Piirid:
#   mehed:  alla 170 – lühike, 170–185 – keskmine, üle 185 – pikk
#   naised: alla 160 – lühike, 160–175 – keskmine, üle 175 – pikk
print("\n--- 7. Pikkus ja sugu ---")
sugu = input("Sisesta oma sugu (M/mees või N/naine): ").strip().lower()

if sugu in ("m", "mees", "n", "naine"):
    try:
        pikkus_cm = float(input("Sisesta oma pikkus sentimeetrites: "))
        if pikkus_cm <= 0:
            print("Viga: pikkus peab olema positiivne.")
        elif sugu in ("m", "mees"):
            if pikkus_cm < 170:
                print("Sa oled lühike mees.")
            elif pikkus_cm <= 185:
                print("Sa oled keskmise pikkusega mees.")
            else:
                print("Sa oled pikk mees.")
        else:
            if pikkus_cm < 160:
                print("Sa oled lühike naine.")
            elif pikkus_cm <= 175:
                print("Sa oled keskmise pikkusega naine.")
            else:
                print("Sa oled pikk naine.")
    except ValueError:
        print("Viga: pikkus peab olema arv.")
else:
    print("Viga: sugu peab olema M, mees, N või naine.")


# 8. POES
# Hinnad on juhuslikud. Iga toote kohta küsitakse eraldi, kas seda ostetakse.
print("\n--- 8. Poes ---")
piima_hind = round(random.uniform(0.5, 3), 2)
leiva_hind = round(random.uniform(0.5, 3), 2)
vorsti_hind = round(random.uniform(0.5, 3), 2)

tšekk = ""   # siia kogume tšeki read
kokku = 0

# --- piim ---
if input(f"Kas soovid osta piima ({piima_hind} €)? (jah/ei) ").strip().lower() == "jah":
    kogus = input("Mitu tükki? ").strip()
    if kogus.isdigit():
        summa = int(kogus) * piima_hind
        kokku += summa
        tšekk += f"Piim    {kogus} tk x {piima_hind:.2f} € = {summa:.2f} €\n"
    else:
        print("Viga: kogus peab olema täisarv – piima ei lisatud.")

# --- leib ---
if input(f"Kas soovid osta leiba ({leiva_hind} €)? (jah/ei) ").strip().lower() == "jah":
    kogus = input("Mitu tükki? ").strip()
    if kogus.isdigit():
        summa = int(kogus) * leiva_hind
        kokku += summa
        tšekk += f"Leib    {kogus} tk x {leiva_hind:.2f} € = {summa:.2f} €\n"
    else:
        print("Viga: kogus peab olema täisarv – leiba ei lisatud.")

# --- vorst ---
if input(f"Kas soovid osta vorsti ({vorsti_hind} €)? (jah/ei) ").strip().lower() == "jah":
    kogus = input("Mitu tükki? ").strip()
    if kogus.isdigit():
        summa = int(kogus) * vorsti_hind
        kokku += summa
        tšekk += f"Vorst   {kogus} tk x {vorsti_hind:.2f} € = {summa:.2f} €\n"
    else:
        print("Viga: kogus peab olema täisarv – vorsti ei lisatud.")

print("\n------ TŠEKK ------")
if tšekk == "":
    print("Sa ei ostnud midagi.")
else:
    print(tšekk, end="")
print(f"Kokku: {kokku:.2f} €")


# 9. RUUT
# Ruut saab olla siis, kui kõik neli külge on positiivsed ja võrdsed.
print("\n--- 9. Ruut ---")
try:
    a = float(input("Sisesta 1. külje pikkus: "))
    b = float(input("Sisesta 2. külje pikkus: "))
    c = float(input("Sisesta 3. külje pikkus: "))
    d = float(input("Sisesta 4. külje pikkus: "))

    if a <= 0 or b <= 0 or c <= 0 or d <= 0:
        print("Viga: kõik küljed peavad olema positiivsed.")
    elif a == b == c == d:
        print("Nendest külgedest saab teha ruudu.")
    else:
        print("Nendest külgedest ruutu teha ei saa.")
except ValueError:
    print("Viga: küljed peavad olema arvud.")


# 10. MATEMAATIKA
print("\n--- 10. Matemaatika ---")
try:
    x = float(input("Sisesta esimene arv: "))
    y = float(input("Sisesta teine arv: "))
    tehe = input("Vali tehe (+, -, *, /): ").strip()

    if tehe == "+":
        print(f"{x} + {y} = {x + y}")
    elif tehe == "-":
        print(f"{x} - {y} = {x - y}")
    elif tehe == "*":
        print(f"{x} * {y} = {x * y}")
    elif tehe == "/":
        # Nulliga jagamist kontrollime ise, et Python viga ei annaks
        if y == 0:
            print("Nulliga jagada ei saa.")
        else:
            print(f"{x} / {y} = {x / y}")
    else:
        print("Viga: tundmatu tehe. Vali +, -, * või /.")
except ValueError:
    print("Viga: sisestatud väärtus ei ole number.")


# 11. JUUBEL
# Juubel on siis, kui vanus jagub 5-ga.
print("\n--- 11. Juubel ---")
aasta_tekst = input("Sisesta oma sünniaasta: ").strip()
praegune_aasta = date.today().year

if aasta_tekst.isdigit() and int(aasta_tekst) <= praegune_aasta:
    vanus = praegune_aasta - int(aasta_tekst)
    print(f"Sa saad sel aastal {vanus}-aastaseks.")
    if vanus % 5 == 0:
        print("Sel aastal on sul juubel! Palju õnne!")
    else:
        jaanud = 5 - vanus % 5
        print(f"Sel aastal juubelit ei ole. Järgmise juubelini on {jaanud} aastat.")
else:
    print("Viga: sünniaasta peab olema täisarv ja mitte tulevikus.")


# 12. MÜÜK
# Kuni 10 € (k.a) – 10% allahindlust, üle 10 € – 20% allahindlust.
print("\n--- 12. Müük ---")
try:
    hind = float(input("Sisesta toote hind (€): "))
    if hind < 0:
        print("Viga: hind ei saa olla negatiivne.")
    elif hind <= 10:
        print(f"Hind pärast 10% allahindlust on {hind * 0.9:.2f} €.")
    else:
        print(f"Hind pärast 20% allahindlust on {hind * 0.8:.2f} €.")
except ValueError:
    print("Viga: hind peab olema arv.")


# 13. JALGPALLIMEESKOND
# Meeskonda võetakse ainult 16–18-aastaseid mehi.
# Kõigepealt küsime sugu; naiselt vanust ei küsita.
print("\n--- 13. Jalgpallimeeskond ---")
sugu = input("Sisesta oma sugu (M/mees või N/naine): ").strip().lower()

if sugu in ("n", "naine"):
    print("Kahjuks see meeskond ei sobi sulle – meeskonda võetakse ainult mehi.")
elif sugu in ("m", "mees"):
    vanus_tekst = input("Kui vana sa oled? ").strip()
    if vanus_tekst.isdigit():
        vanus = int(vanus_tekst)
        if 16 <= vanus <= 18:
            print("Sobid meeskonda!")
        else:
            print("Kahjuks ei sobi – meeskonda võetakse ainult 16–18-aastaseid.")
    else:
        print("Viga: vanus peab olema täisarv.")
else:
    print("Viga: sugu peab olema M, mees, N või naine.")


# 14. BUSSIDE LOGISTIKA
print("\n--- 14. Busside logistika ---")
inimesed_tekst = input("Mitu inimest on vaja vedada? ").strip()
kohad_tekst = input("Mitu kohta on ühes bussis? ").strip()

if inimesed_tekst.isdigit() and kohad_tekst.isdigit() \
        and int(inimesed_tekst) > 0 and int(kohad_tekst) > 0:
    inimesed = int(inimesed_tekst)
    kohad = int(kohad_tekst)

    bussid = inimesed // kohad      # täis bussid
    jaak = inimesed % kohad         # inimesed, kes täis bussidesse ei mahtunud

    if jaak == 0:
        # Inimesed jagunevad täpselt – ka viimane buss on täis
        viimases = kohad
    else:
        # Vaja on veel üht bussi ülejäänud inimeste jaoks
        bussid += 1
        viimases = jaak

    print(f"Vaja on {bussid} bussi.")
    print(f"Viimases bussis on {viimases} inimest.")
else:
    print("Viga: mõlemad väärtused peavad olema positiivsed täisarvud.")
