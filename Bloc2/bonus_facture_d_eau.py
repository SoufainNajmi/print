volume = float(input("entrez le volume en m3 : "))

if volume <= 6:
    some = volume * 2

elif volume <= 14:
    some = volume * 5

else:
    some = volume * 8

print(f"Volume en m3 : {volume}")
print(f"À payer : {some} DH")
