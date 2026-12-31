prix = int(input("Entrer le prix : "))
def calcul_total(prix, remise=5, frais=5):

    reduction = prix * remise / 100

    total = prix - reduction + frais

    return total
print("Total :", calcul_total(prix, remise=0, frais=5))
