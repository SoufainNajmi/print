def double(x):
    return x * 2
# pour tester la fonction double, on peut utiliser les assertions suivantes :
#assert c est une methode pour verifier que la fonction double fonctionne correctement
assert double(0) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")
#--------------------------------------------------
def mention(note):
    if note >= 16:
        print("excellent")
    elif note >= 14:
        print("tres bien")
    elif note >= 12:
        print("bien")
    elif note >= 10:
        print("passable")
    else:
        print("insuffisant")
mention(15)
