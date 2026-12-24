phrase = input("Saisissez une phrase relative au domaine biomédical : ")
print(phrase.upper())
print(phrase.lower())
print(len(phrase))
mots = phrase.split()
print(len(mots))
nb_voyelles = 0
for c in phrase.lower():
    if c in "aeiouy":
        nb_voyelles += 1
print("nbr de voyelles :", nb_voyelles)
for mot in mots:
    print("mot separement :", mot)
print("le mot le plus long est :", max(mots, key=len))