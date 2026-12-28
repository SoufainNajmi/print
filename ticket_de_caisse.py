article = input("entrer le nom de article :")
prix = float(input("entrer le prix de article :"))
quantite = int(input("entrer la quantite de article :"))
remise = float(input("entrer le remise de article :"))
Total = prix * quantite
remise = Total * remise/100
Total_remise = Total - remise
print(f"{quantite} x {article}")
print(f"Total:{Total}")
print(f"remise:{remise}")
print(f"le total_remise{Total_remise}")
