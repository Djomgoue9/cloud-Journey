#une fonction ou on utilise sum et len pour determiner la moyenne

def moyenne(liste):
    return sum(liste) / len(liste)

#demander les notes a l#utilisateur
notes = []

nombre_notes = int(input("Combien de notes veux-tu entrer ? "))

for i in range(nombre_notes):
    note = float(input(f"Entre la note {i + 1} : "))
    notes.append(note)

#Afficher la moyenne
print(f"Ta moyenne est : {moyenne(notes):.2f}/20")
