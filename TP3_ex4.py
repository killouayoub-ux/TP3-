P=int(input("donner un nombre entier positif: "))
S=0
for i in range(1,P) :
    if P%i==0:
        S=S+i
if S==P:
    print("parfait")
else:
    print("imparfait")



