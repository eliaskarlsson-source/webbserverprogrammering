def är_jämnt(tal):
    if tal % 2 == 0:
        return True
    else:
        return False


try:
    input_tal = int(input("Ange ett heltal: "))
    if är_jämnt(input_tal):
        print(f"{input_tal} är ett jämnt tal.")
    else:
        print(f"{input_tal} är ett udda tal.")
except ValueError:
    print("Ange ett giltigt heltal.")


def hitta_största(*tal):
    största = tal[0]
    for nummer in tal:
        if nummer > största:
            största = nummer
    return största

try:
    tal_lista = input("Ange en lista med heltal, separerade med mellanslag: ")
    tal = [int(n) for n in tal_lista.split()]
    print(f"Det största talet är: {hitta_största(*tal)}")
except ValueError:
    print("Ange giltiga heltal.")

def skapa_presentation(namn, ålder, stad):
    presentation = f"Hej, jag heter {namn}, jag är {ålder} år gammal och bor i {stad}."
    return presentation
try:
    namn = input("Ange ditt namn: ")
    ålder = int(input("Ange din ålder: "))
    stad = input("Ange din stad: ")
    print(skapa_presentation(namn, ålder, stad))
except ValueError:
    print("Ange en giltig ålder.")

def räkna_ord(text, **filter):
    ord_lista = text.split()
    if "min_längd" in filter:
        ord_lista = [ord for ord in ord_lista if len(ord) >= filter["min_längd"]]
    if "max_längd" in filter:
        ord_lista = [ord for ord in ord_lista if len(ord) <= filter["max_längd"]]
    return len(ord_lista)
try:
    text = input("Ange en text: ")
    min_längd = input("Ange minsta ordlängd (eller tryck Enter för ingen gräns): ")
    max_längd = input("Ange största ordlängd (eller tryck Enter för ingen gräns): ")
    filter_args = {}
    if min_längd:
        filter_args["min_längd"] = int(min_längd)
    if max_längd:
        filter_args["max_längd"] = int(max_längd)
    print(f"Antal ord som matchar kriterierna: {räkna_ord(text, **filter_args)}")
except ValueError:
    print("Ange giltiga heltal för längdgränser.")

