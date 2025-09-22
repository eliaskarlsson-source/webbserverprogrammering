from person import Person

class Lärare(Person):
    def __init__(self, namn, ålder, ämne):
        super().__init__(namn, ålder)
        self.ämne = ämne
    
    def presentera(self):
        return f"Hej, jag heter {self.namn}, är {self.ålder} år gammal och undervisar i {self.ämne}."

