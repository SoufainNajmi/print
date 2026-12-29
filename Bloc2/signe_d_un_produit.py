a = int(input("Entrer nombre 1 : "))
b = int(input("Entrer nombre 2 : "))

if a == 0 or b == 0:
    print(f"a = {a}\nb = {b}\nProduit nul")

elif (a > 0 and b > 0) or (a < 0 and b < 0):
    print(f"a = {a}\nb = {b}\nProduit positif")

else:
    print(f"a = {a}\nb = {b}\nProduit négatif")
