LIEUX = {
    "oree": {
        "nom": "Orée de la forêt",
        "description": "Les arbres forment un mur sombre devant toi. Un sentier étroit s'enfonce entre les troncs.",
        "sorties": {
            "nord": "clairiere",
        },
    },
    "clairiere": {
        "nom": "Clairière",
        "description": "Une clairière silencieuse, éclairée par une lumière pâle. Des pierres anciennes dépassent de l'herbe.",
        "sorties": {
            "sud": "oree",
            "est": "ruines",
        },
    },
    "ruines": {
        "nom": "Ruines",
        "description": "Des murs effondrés, couverts de mousse. L'air y est plus froid qu'ailleurs.",
        "sorties": {
            "ouest": "clairiere",
        },
    },
}


def afficher_aide():
    print("\nCommandes disponibles :")
    print("- aide : afficher cette aide")
    print("- regarder : décrire le lieu actuel")
    print("- nord, sud, est, ouest : se déplacer")
    print("- prendre : prendre un objet présent ici")
    print("- inventaire : afficher ton inventaire")
    print("- quitter : quitter le jeu")


def decrire_lieu(lieu_id, objets_au_sol):
    lieu = LIEUX[lieu_id]
    print(f"\n{lieu['nom']}")
    print(lieu["description"])

    objets = objets_au_sol.get(lieu_id, [])
    if objets:
        print(f"Tu vois : {', '.join(objets)}")

    sorties = ", ".join(lieu["sorties"])
    print(f"Sorties : {sorties}")


def main():
    print("=== Text RPG ===")

    nom = input("Quel est le nom de ton personnage ? ").strip()
    if not nom:
        nom = "Aventurier"

    points_de_vie = 20
    lieu_actuel = "oree"
    inventaire = []
    objets_au_sol = {
        "clairiere": ["épée rouillée"],
    }

    print(f"\nBienvenue, {nom}.")
    print(f"Points de vie : {points_de_vie}")

    decrire_lieu(lieu_actuel, objets_au_sol)
    afficher_aide()

    while True:
        commande = input("\n> ").strip().lower()

        if commande == "aide":
            afficher_aide()
        elif commande == "regarder":
            decrire_lieu(lieu_actuel, objets_au_sol)
        elif commande in ("nord", "sud", "est", "ouest"):
            sorties = LIEUX[lieu_actuel]["sorties"]
            if commande in sorties:
                lieu_actuel = sorties[commande]
                decrire_lieu(lieu_actuel, objets_au_sol)
            else:
                print("Tu ne peux pas aller par là.")
        elif commande == "prendre":
            objets = objets_au_sol.get(lieu_actuel, [])
            if objets:
                objet = objets.pop(0)
                inventaire.append(objet)
                print(f"Tu prends : {objet}.")
            else:
                print("Il n'y a rien à prendre ici.")
        elif commande == "inventaire":
            if inventaire:
                print("\nInventaire :")
                for objet in inventaire:
                    print(f"- {objet}")
            else:
                print("\nTon inventaire est vide.")
        elif commande == "quitter":
            print(f"À bientôt, {nom}.")
            break
        elif commande == "":
            continue
        else:
            print("Commande inconnue. Tape « aide » pour voir les commandes disponibles.")


if __name__ == "__main__":
    main()
