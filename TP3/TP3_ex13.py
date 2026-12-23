N = int(input("Entrez un entier N : "))

print(f"Nombres premiers entre 2 et {N} :")
for nbr in range(2, N + 1):
    est_premier = True
    for i in range(2, int(nbr**0.5) + 1):
        if nbr % i == 0:
            est_premier = False
            break
    if est_premier:
        print(nbr, end=" ")
print()