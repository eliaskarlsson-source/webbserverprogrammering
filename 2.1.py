def räkna_vokaler(text):
    vokaler = "aeiouyåäö"
    antal = 0
    for bokstav in text:
        if bokstav in vokaler:
            antal += 1
    return antal

