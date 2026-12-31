n = int(input("Entrer un nombre : "))
def est_premier(n):

    if n < 2:
        return False

    i = 2

    while i < n:
        if n % i == 0:
            return False

        i += 1

    return True
if est_premier(n):
    print(f"{n} est un nombre premier.")
else:
    print(f"{n} n est pas un nombre premier.")
