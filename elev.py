from person import Person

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
