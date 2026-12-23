chaine = input("Entrez une chaîne à compresser : ")
resultat = ""

if chaine:
    i = 0
    while i < len(chaine):
        caractere = chaine[i]
        compteur = 1
        while i + 1 < len(chaine) and chaine[i + 1] == caractere:
            compteur += 1
            i += 1
        resultat += caractere + str(compteur)
        i += 1

print(f"Résultat affiché : {resultat}")