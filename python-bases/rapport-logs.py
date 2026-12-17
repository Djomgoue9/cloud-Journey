
chemin = "logs-exemple.txt"

compteurs = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

with open(chemin, encoding="utf-8") as f:
    for ligne in f:
        morceaux = ligne.split(maxsplit=3)

        if len(morceaux) != 4:
            print("Ligne mal formée :", ligne.strip())
            continue

        niveau = morceaux[2]

        if niveau in compteurs:
            compteurs[niveau] += 1

print("Rapport des logs :")

for niveau, nombre in compteurs.items():
    print(f"{niveau} : {nombre}")
