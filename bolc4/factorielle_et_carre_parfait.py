n = int(input("Entrer un nombre : "))
def factorielle(n):
    resultat = 1

    for i in range(1, n + 1):
        resultat = resultat * i

    return resultat
print(f"La factorielle de {n} est : {factorielle(n)}")
#------------------------------------------------------
nombre = int(input("Entrer un nombre : "))
def est_carre_parfait(nombre):
    if nombre < 0:
        return False

    i = 0

    while i * i <= nombre:
        if i * i == nombre:
            return True

        i += 1

    return False
if est_carre_parfait(nombre):
    print(f"{nombre} est un carre parfait.")
else:
    print(f"{nombre} n est pas un carre parfait.")
