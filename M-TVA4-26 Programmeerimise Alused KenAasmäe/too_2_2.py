nimi = input("Sisesta oma nimi: ").strip()
if not nimi.isalpha():  #if-lause lõppu oli puudu koolon (:)
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber"
nimi = nimi.capitalize()  #capitalize() tagastab uue sõne, see tuli muutujasse tagasi salvestada

try:
    temp = int(input("Mitu kraadi on õues? "))
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip().lower()  #lisatud .lower(), et ka "Jah" või "JAH" töötaks

if temp < -10:  #kõige külmem tingimus peab olema esimene, muidu ei jõuta selleni kunagi (temp < 5 püüab selle kinni)
    riided = "talvejope, müts ja kindad"
elif temp < 5:  #tõstetud teiseks, et -10 kontroll toimuks enne
    riided = "soe jope ja müts"
elif temp < 15:  #Pythonis on "elif", mitte "else if"
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah":  #võrdlemiseks on vaja "==", üks "=" on omistamine
    riided += " ja vihmavari"  #"+=" lisab vihmavarju juurde, "=" kirjutas varasemad riided üle

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.") #sõne ette oli puudu "f", muidu muutujaid ei asendata

if temp >= 25 and vihm != "jah":  # "or" asemel "and" päikesekreemi on vaja siis, kui on soe JA ei saja
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")
