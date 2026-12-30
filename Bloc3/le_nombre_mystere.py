nombre = 37
i = 0

while True:
    n = int(input("Entrer un nombre : "))
    i += 1

    if n < nombre:
        print("Le nombre plus grand")

    elif n > nombre:
        print("Le nombre plus petit")

    else:
        print(f"trouvee en {i} saisie.")
        break
