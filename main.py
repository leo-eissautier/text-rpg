def main():
    print("=== Text RPG ===")

    nom = input("Quel est le nom de ton personnage ? ").strip()
    if not nom:
        nom = "Aventurier"

    points_de_vie = 20

    print(f"\nBienvenue, {nom}.")
    print(f"Points de vie : {points_de_vie}")
    print("Tu te réveilles à l'orée d'une forêt sombre.")

if __name__ == "__main__":
    main()
