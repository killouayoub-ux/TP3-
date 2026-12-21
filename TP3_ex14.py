chaine = input("Entrez une chaîne : ")
resultat = ""

for c in chaine:
    # Vérifier si le caractère n'est pas déjà dans le résultat
    deja_present = False
    for r in resultat:
        if r == c:
            deja_present = True
            break
    if not deja_present:
        resultat += c

print(f"Caractères distincts : {resultat}")