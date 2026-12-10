# Je veux faire un carnet d'adresses en ligne de commandes. la structure est:
# contact={} avec nom {"tel". ..., "email", ...} et les $ actions :
# ajouter, chercher, supprimer, quitter.

#ajouter_contact crée une entrée dans le dictionnaire : la clé est le nom, et la valeur est un petit dictionnaire {"tel": ..., "email": ...}. Si le nom existe déjà, il est remplacé.

def ajouter_contact(contacts, nom, tel, email):
    contacts[nom] = {"tel": tel, "email": email}
    print(f"Contact '{nom}' ajouté.")

#chercher_contact utilise contacts.get(nom), qui renvoie None au lieu de planter si le nom n'existe pas. C'est pour ça qu'on peut tester if contact: juste après.

def chercher_contact(contacts, nom):
    contact = contacts.get(nom)
    if contact:
        print(f"{nom} - Tél : {contact['tel']} - Email : {contact['email']}")
    else:
        print(f"Aucun contact nommé '{nom}'.")

#supprimer_contact vérifie if nom in contacts avant del contacts[nom], car del sur une clé absente provoquerait une erreur KeyError.


def supprimer_contact(contacts, nom):
    if nom in contacts:
        del contacts[nom]
        print(f"Contact '{nom}' supprimé.")
    else:
        print(f"Aucun contact nommé '{nom}'.")


def main():
    contacts = {}
    while True:
        print("\n1. Ajouter  2. Chercher  3. Supprimer  4. Quitter")
        choix = input("Ton choix : ").strip()

        if choix == "1":
            nom = input("Nom : ").strip()
            tel = input("Téléphone : ").strip()
            email = input("Email : ").strip()
            ajouter_contact(contacts, nom, tel, email)
        elif choix == "2":
            nom = input("Nom à chercher : ").strip()
            chercher_contact(contacts, nom)
        elif choix == "3":
            nom = input("Nom à supprimer : ").strip()
            supprimer_contact(contacts, nom)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, réessaie.")


if __name__ == "__main__":
    main()
