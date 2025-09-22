class Person:
    def __init__(self, namn, ålder):
        self.namn = namn
        self.ålder = ålder
    
    def presentera(self):
        return f"Hej, jag heter {self.namn} och är {self.ålder} år gammal."