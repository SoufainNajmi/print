total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)
#-----------------------------------------------------------
n = 1

while n <= 5:
    print(n)
    n= n + 1
    # il affiche sana finir
#-----------------------------------------------------------
for i in range(1, 11):

    if i == 4:
        continue

    if i == 8:
        break

    print(i)
    # 1234567 et sortie de la boucle
#-----------------------------------------------------------
while True:

    mot = input("Entrer un mot : ")

    if mot == "stop":
        break

    print("Tu as ecrit :", mot)

print("Programme termine ")
 # entrer +infiniement des mots jusqu'à ce que l'utilisateur tape "stop"