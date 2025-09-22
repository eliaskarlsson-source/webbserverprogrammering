class Person:
    def __init__(self, namn, ålder):
        self.namn = namn
        self.ålder = ålder
    
    def presentera(self):
        return f"Hej, jag heter {self.namn} och är {self.ålder} år gammal."

class Elev(Person):
    def __init__(self, namn, ålder, klass):
        super().__init__(namn, ålder)
        self.klass = klass
    
    def uppdatera_ålder(self, ny_ålder):
        try:
            self.ålder = int(ny_ålder)
            return True
        except ValueError:
            return False
    
    def presentera(self):
        return f"Hej, jag heter {self.namn}, jag är {self.ålder} år gammal och går i klass {self.klass}."

class Lärare(Person):
    def __init__(self, namn, ålder, ämne):
        super().__init__(namn, ålder)
        self.ämne = ämne
    
    def presentera(self):
        return f"Hej, jag heter {self.namn}, är {self.ålder} år gammal och undervisar i {self.ämne}."

# Testa klasserna
if __name__ == "__main__":
    elev1 = Elev("Anna", 15, "9A")
    elev2 = Elev("Erik", 16, "9B")
    lärare1 = Lärare("Bengt", 45, "Matematik")

    print(elev1.presentera())
    elev1.uppdatera_ålder(16)
    print(elev1.presentera())
    print(elev2.presentera())
    print(lärare1.presentera())

