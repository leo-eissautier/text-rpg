def afficher_aide():
    print("\nCommandes disponibles :")
    print("- aide : afficher cette aide")
    print("- regarder : décrire le lieu actuel")
    print("- quitter : quitter le jeu")


def decrire_lieu():
    print("\nOrée de la forêt")
    print("Les arbres forment un mur sombre devant toi.")
    print("Un sentier étroit s'enfonce entre les troncs.")


def main():
    print("=== Text RPG ===")

    nom = input("Quel est le nom de ton personnage ? ").strip()
    if not nom:
        nom = "Aventurier"

    points_de_vie = 20

    print(f"\nBienvenue, {nom}.")
    print(f"Points de vie : {points_de_vie}")

    decrire_lieu()
    afficher_aide()

    while True:
        commande = input("\n> ").strip().lower()

        if commande == "aide":
            afficher_aide()
        elif commande == "regarder":
            decrire_lieu()
        elif commande == "quitter":
            print(f"À bientôt, {nom}.")
            break
        elif commande == "":
            continue
        else:
            print("Commande inconnue. Tape « aide » pour voir les commandes disponibles.")


if __name__ == "__main__":
    main()
