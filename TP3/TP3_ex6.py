chaine = input("Entrer une chaîne de caractères : ")
caractere = input("Entrer un caractère : ")

nombre = 0
for lettre in chaine:
    if lettre == caractere:
        nombre += 1

print("Le caractère", caractere, "apparaît", nombre, "fois dans la chaîne.")
