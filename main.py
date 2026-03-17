import random

#problema 2
nota = int(input("Introdu nota: "))
while nota < 1 or nota > 10:
    print("Nota invalida")
    nota = int(input("Nota:  "))
if nota < 5:
    print("Reexaminare")
elif nota < 7:
    print("Suficient")
elif nota < 9:
    print("Bine")
else:
    print("Excelent")

#problema 3
numar=random.randint(1,50)
incercari=1
print(numar) #acest print este pus pt debug
rezultat=int(input("Ghiceste numarul:"))

while True:
    if(rezultat==numar):
        print("Ai ghicit Incercari:",incercari)
        break
    elif(rezultat>numar):
        rezultat=int(input("Numarul este mai mic, incearca din nou: "))
        incercari+=1
    else:
        rezultat=int(input("Numarul este mai mare, incearca din nou: "))
        incercari+=1

#problema 4
listaOrase=["Bucuresti","Cluj-Napoca","Timisoara","Iasi"]
for index,oras in enumerate(listaOrase):
    print(index,oras)

#problema 5


print("Ghiceste numerele intre 1 si 49")
input("")
