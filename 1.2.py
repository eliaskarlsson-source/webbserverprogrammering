''''name = input("Ange ditt namn:")

while True:
    age = input("Ange din ålder:")
    if age.isdigit():
        age = int(age)
        break
    else:
        print("Ange en giltig ålder")

stora_dagen = 2125 - age

print(f"{name} fyller 100 år {stora_dagen}")

ord = input("skriv något: ").lower()
antal = 0
vokaler  = "aeiouyåäö"

for i in ord:
    if i in vokaler:
        antal += 1

print(f"Det finns {antal} vokaler i {ord}")

vänner = ["Bengt", "Lars", "Ulf", "gunnar"]

vänner.append("Johan")

vänner.remove("Ulf")

books = [
    {"Bok": "Bok1", "författare": "författare1", "utlånad": True, "årtal": 2000}
]
print(books)'''


elever = []

while True:
    namn = input("Ange elevens namn:")
    if namn == "":
        break
    while True:
        age = input("Ange elevens ålder")
        if age.isdigit():
            age = int(age)
            break
        else:
            print("Ange en giltig ålder")
    
    kurser = []
    while True:
        kurs = input("Ange en kurs som eleven går: ")
        if kurs == "":
            break
        kurser.append(kurs)

    elev = {
        "namn": namn,
        "ålder": age,
        "kurser": kurser
    }
    elever.append(elev)