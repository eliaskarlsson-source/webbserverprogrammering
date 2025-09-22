nr1 = 0
nr2 = 0
def dividera(nr1, nr2):
    try:
        resultat = nr1 / nr2
        return resultat
    except ZeroDivisionError:
        return "Det går inte att dividera med noll"

try:
    nr1 = float(input("Ange ett tal: "))
    nr2 = float(input("Ange ett tal till: "))
    print(dividera(nr1, nr2))
except ValueError:
    print("Ange giltiga tal")