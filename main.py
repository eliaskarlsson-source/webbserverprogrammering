from person import Person
from elev import Elev
from lärare import Lärare

if __name__ == "__main__":
    elev1 = Elev("Anna", 15, "9A")
    elev2 = Elev("Erik", 16, "9B")
    lärare1 = Lärare("Bengt", 45, "Matematik")

    print(elev1.presentera())
    elev1.uppdatera_ålder(16)
    print(elev1.presentera())
    print(elev2.presentera())
    print(lärare1.presentera())