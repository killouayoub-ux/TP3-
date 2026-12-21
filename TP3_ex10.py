nombre = int(input("Entrez un entier positif : "))
temp = nombre
somme_factorielles = 0

while temp > 0:
    chiffre = temp % 10
    # Calcul de la factorielle du chiffre
    fact = 1
    for i in range(1, chiffre + 1):
        fact *= i
    somme_factorielles += fact
    temp //= 10

if somme_factorielles == nombre and nombre >= 0:
    print(f"{nombre} est un nombre fort.")
else:
    print(f"{nombre} n'est pas un nombre fort.")