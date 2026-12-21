N=int(input("Entre le nombre naturel choisi : "))
S=0
if N>0:
   for i in range(1,N+1):
        S=S+1/i
print(S)   
