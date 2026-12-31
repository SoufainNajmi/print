
n = int(input("Entrer un nombre : "))

etapes = 0
maximum = n

while n != 1:

    if n % 2 == 0:
        n = n // 2

    else:
        n = n * 3 + 1

    etapes = etapes + 1

    if n > maximum:
        maximum = n

print("Nombre d tapes :", etapes)
print("Maximum rencontr:", maximum)
