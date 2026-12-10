# Je veux faire un carnet d'adresses en ligne de commandes. la structure est:
# contact={} avec nom {"tel". ..., "email", ...} et les $ actions :
# ajouter, chercher, supprimer, quitter.

def ajouter_contact(contacts, nom, tel, email):
    contacts[nom] = {"tel": tel, "email": email}
    print(f"Contact '{nom}' ajouté.")


def chercher_contact(contacts, nom):
    contact = contacts.get(nom)
    if contact:
        print(f"{nom} - Tél : {contact['tel']} - Email : {contact['email']}")
    else:
        print(f"Aucun contact nommé '{nom}'.")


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
