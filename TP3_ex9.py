chaine = input("Entrez une chaîne : ")

epuree = ""
for c in chaine:
    if c != " ":
        epuree += c.lower()

# Inversion de la chaîne épurée
inverse = ""
for c in epuree:
    inverse = c + inverse

if epuree == inverse and len(epuree) > 0:
    print("C'est un palindrome.")
else:
    print("Ce n'est pas un palindrome.")