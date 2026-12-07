#Ce code nous aide a determiner la mention d'une moyenne
note = float(input("Entre ta note sur 20 : "))

if note < 0 or note > 20:
    print("Note invalide !")
elif note < 10:
    print("Mention : Insuffisant")
elif note < 12:
    print("Mention : Passable")
elif note < 14.:
    print("Mention : Assez-bien")
elif note < 16:
    print("Mention : Bien")
else:
    print("Mention : Tres.bien")
