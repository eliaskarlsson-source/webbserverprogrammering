def bok(favorit_bok, författare, titel, årtal):
    bok = {
        "bok": favorit_bok,
        "författare": författare,
        "titel": titel,
        "årtal": årtal
    }
    return bok

try:
    favorit_bok = input("Ange bok:")
    författare = input("Ange författare:")
    titel = input("Ange titel:")
    årtal = int(input("Ange årtal:"))
    print(bok(favorit_bok, författare, titel, årtal))
except ValueError:
    print("Ange ett giltigt årtal")