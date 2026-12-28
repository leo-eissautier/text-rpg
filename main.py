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
    print("- quitter : quitter le jeu")


def decrire_lieu(lieu_id):
    lieu = LIEUX[lieu_id]
    print(f"\n{lieu['nom']}")
    print(lieu["description"])
    sorties = ", ".join(lieu["sorties"])
    print(f"Sorties : {sorties}")


def main():
    print("=== Text RPG ===")

    nom = input("Quel est le nom de ton personnage ? ").strip()
    if not nom:
        nom = "Aventurier"

    points_de_vie = 20
    lieu_actuel = "oree"

    print(f"\nBienvenue, {nom}.")
    print(f"Points de vie : {points_de_vie}")

    decrire_lieu(lieu_actuel)
    afficher_aide()

    while True:
        commande = input("\n> ").strip().lower()

        if commande == "aide":
            afficher_aide()
        elif commande == "regarder":
            decrire_lieu(lieu_actuel)
        elif commande in ("nord", "sud", "est", "ouest"):
            sorties = LIEUX[lieu_actuel]["sorties"]
            if commande in sorties:
                lieu_actuel = sorties[commande]
                decrire_lieu(lieu_actuel)
            else:
                print("Tu ne peux pas aller par là.")
        elif commande == "quitter":
            print(f"À bientôt, {nom}.")
            break
        elif commande == "":
            continue
        else:
            print("Commande inconnue. Tape « aide » pour voir les commandes disponibles.")


if __name__ == "__main__":
    main()
