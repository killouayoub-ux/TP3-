chaine = input("Entrez une chaîne : ")
caractere = input("Entrez le caractère à rechercher : ")
compteur = 0

for c in chaine:
    if c == caractere:
        compteur += 1

print(f"Le caractère '{caractere}' apparaît {compteur} fois.")