# Mängu nimi: Viimane Lend
# Autor Henri Lemvald, Ken-Andre Aasmäe
# Lugu: ärkad kosmoselaevas, mille mootor on rikkis. Kas jõuad koju?

import random


# ABIFUNKTSIOON: küsib valikut, kuni sisestus on lubatud 
# Valikut võrreldakse tekstina, nii et tähe või vale numbri korral mäng kokku ei jookse.
def kysi_valik(lubatud):
    while True:
        valik = input("Sinu valik > ").strip()
        if valik in lubatud:
            return valik
        print(f"Sellist valikut pole. Vali üks neist: {', '.join(lubatud)}")


mangi_uuesti = "jah"

#  MÄNGU TSÜKKEL (mängu saab uuesti mängida) 
while mangi_uuesti == "jah":

    #  ALGUS 
    print("\n=== VIIMANE LEND ===")
    nimi = input("Mis on sinu nimi? > ").strip().capitalize()
    if nimi == "" or not nimi.isalpha():
        print("See ei sobi nimeks. Hakkan sind kutsuma Kapteniks.")
        nimi = "Kapten"

    elud = 3
    punktid = 0
    lopp = ""  # siia salvestatakse, milline lõpp tuli

    print(f"\nTere, {nimi}! Ärkad kosmoselaeva kajutis. Häirekell undab.")
    print("Arvuti ütleb: „MOOTOR ON RIKKIS. HAPNIKKU JÄTKUB 30 MINUTIKS.“")

    # ESIMENE OTSUS 
    print("\nMida teed?")
    print("1 - Lähed masinaruumi mootorit vaatama")
    print("2 - Lähed kaptenisillale")
    print("3 - Hüppad põgenemiskapslisse")
    valik = kysi_valik(["1", "2", "3"])

    # HARU 1: MASINARUUM 
    if valik == "1":
        punktid += 10
        print("\nMasinaruumi uks on lukus. Ekraanil on mõistatus:")
        print("„Mis planeedilt see laev kunagi startis?“")

        #  MÕISTATUS (tekstivastus, kuni elud otsa saavad) 
        uks_lahti = False
        while elud > 0 and not uks_lahti:
            vastus = input("Vastus > ").strip().lower()
            if vastus == "maa":
                print("Uks avaneb sisinal!")
                punktid += 20
                uks_lahti = True
            elif vastus == "42":
                # SALAJANE LÕPP 
                lopp = "salajane"
                break
            else:
                elud -= 1
                print(f"Vale vastus! Saad elektrilöögi. Elusid alles: {elud}")

        if lopp == "salajane":
            print("\nEkraan vilgub: „ÕIGE VASTUS ELULE, UNIVERSUMILE JA KÕIGELE.“")
            print("Seinast avaneb salauks ja robotteener toob sulle tassi teed.")
            print("Ta parandab mootori ise ära. Sina lihtsalt jood teed.")
            punktid += 100
        elif not uks_lahti:
            lopp = "kaotus"
            print("\nSaad liiga palju elektrilööke ja kukud põrandale...")
        else:
            # TEINE OTSUS (masinaruumis)
            print("\nMootor suitseb. Mida teed?")
            print("1 - Vahetad läbipõlenud kaitsme")
            print("2 - Lööd mootorit haamriga")
            print("3 - Helistad Maale abi saamiseks")
            valik2 = kysi_valik(["1", "2", "3"])

            if valik2 == "1":
                # JUHUSLIKKUS: täringuvise
                tarin = random.randint(1, 6)
                print(f"Su käed värisevad... (täring: {tarin})")
                if tarin >= 3:
                    print("Kaitse klõpsab paika. Mootor käivitub!")
                    punktid += 30
                    lopp = "voit"
                else:
                    elud -= 1
                    print(f"Kaitse kukub põrandale ja sa lööd pea ära. Elusid: {elud}")
                    # KOLMAS OTSUS 
                    print("\nProovid veel kord?")
                    print("1 - Jah, proovin uuesti")
                    print("2 - Ei, lähen põgenemiskapslisse")
                    valik3 = kysi_valik(["1", "2"])
                    if valik3 == "1" and random.randint(1, 6) >= 2:
                        print("Seekord õnnestub! Mootor käivitub!")
                        punktid += 20
                        lopp = "voit"
                    elif valik3 == "1":
                        print("Jälle ebaõnn. Hapnik saab otsa...")
                        lopp = "kaotus"
                    else:
                        lopp = "yllatus"
            elif valik2 == "2":
                elud -= 2
                print(f"Mootor plahvatab! Elusid alles: {elud}")
                lopp = "kaotus" if elud <= 0 else "yllatus"
            else:
                print("Maa vastab: „Abi on teel... 300 aasta pärast.“")
                lopp = "kaotus"

    #  HARU 2: KAPTENISILD 
    elif valik == "2":
        punktid += 10
        print("\nKaptenisillal näed, et laev kihutab asteroidivööndi poole!")

        #  TEINE OTSUS (sillal) 
        print("1 - Juhid laeva käsitsi asteroidide vahelt läbi")
        print("2 - Saadad hädaabisignaali")
        valik2 = kysi_valik(["1", "2"])

        if valik2 == "1":
            #  KOLMAS OTSUS 
            print("\nKaks asteroidi lähenevad. Kummale poole põikad?")
            print("1 - Vasakule")
            print("2 - Paremale")
            valik3 = kysi_valik(["1", "2"])
            ohutu_pool = random.choice(["1", "2"])  # juhuslik õige pool
            if valik3 == ohutu_pool:
                print("Lendad täpselt nende vahelt läbi! Laev jõuab kaubajaama.")
                punktid += 40
                lopp = "voit"
            else:
                elud -= 2
                print(f"PAUK! Asteroid riivab laeva. Elusid alles: {elud}")
                lopp = "kaotus"
        else:
            print("Signaali võtab vastu... kosmosepiraatide laev.")
            lopp = "yllatus"

    # HARU 3: PÕGENEMISKAPSEL 
    else:
        lopp = "yllatus"

    # LÕPUD
    print("\n" + "=" * 30)
    if lopp == "voit":
        print(f"VÕIT! {nimi}, sa jõudsid turvaliselt koju. Sind tervitatakse kangelasena!")
    elif lopp == "kaotus":
        print(f"KAOTUS. {nimi}, laev triivib igaveseks tähtede vahel...")
    elif lopp == "yllatus":
        print(f"ÜLLATUS! {nimi}, sa maandud võõral planeedil, kus rohelised")
        print("tulnukad kuulutavad su oma kuningaks.")
    elif lopp == "salajane":
        print(f"SALAJANE LÕPP! {nimi}, sa leidsid laeva saladuse. Väga vähesed leiavad selle.")

    # TULEMUSED
    print(f"Elusid alles: {max(elud, 0)} | Punkte kokku: {punktid}")
    print("=" * 30)

    # UUESTI MÄNGIMINE
    mangi_uuesti = input("\nKas tahad uuesti mängida? (jah/ei) > ").strip().lower()

print("Aitäh mängimast!")