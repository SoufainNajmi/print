note = int(input("entrer la note :"))
if note > 0 and note <= 20:
    if note >= 10 and note < 12:
        print("passable")
    elif note >= 12 and note < 14:
        print("assez bien")
    elif note >= 14 and note < 16:
        print("bien")
    elif note >= 16 and note <= 20:
        print("tres bien")
else:
    print("note invalide")
