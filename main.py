import random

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
    print("- carte : afficher la carte du monde")
    print("- nord, sud, est, ouest : se déplacer")
    print("- prendre : prendre un objet présent ici")
    print("- inventaire : afficher ton inventaire")
    print("- sante : affiche ton nombre de points de vie")
    print("- boire : boire une potion de soin")
    print("- attaquer : attaquer l'adversaire présent ici")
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

def afficher_carte(lieu_actuel):
    noms_lieux = {cle: LIEUX[cle]["nom"] for cle in LIEUX}
    noms_lieux["oree"] = "Orée"
    for lieu in noms_lieux:
        if lieu_actuel == lieu:
            noms_lieux[lieu] = "* " + noms_lieux[lieu]
            break

    print(f"[ {noms_lieux['clairiere']:^11} ] \u2014 [ {noms_lieux['ruines']:^11} ]")
    print("       |")
    print(f"[ {noms_lieux['oree']:^11} ]")


def main():
    print("=== Text RPG ===")

    nom = input("Quel est le nom de ton personnage ? ").strip()
    if not nom:
        nom = "Aventurier"

    points_de_vie_max = 20
    points_de_vie = points_de_vie_max
    lieu_actuel = "oree"
    inventaire = []
    objets_au_sol = {
        "clairiere": ["épée rouillée", "potion de soin"],
    }

    points_de_vie_adversaire = 12
    adversaire_vaincu = False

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
        elif commande == "carte":
            afficher_carte(lieu_actuel)
        elif commande in ("nord", "sud", "est", "ouest"):
            sorties = LIEUX[lieu_actuel]["sorties"]
            if commande in sorties:
                lieu_actuel = sorties[commande]
                decrire_lieu(lieu_actuel, objets_au_sol)
                if lieu_actuel == "ruines" and not adversaire_vaincu:
                    print("Un squelette gardien se dresse devant toi !")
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
        elif commande == "sante":
            print(f"Points de vie : {points_de_vie}/{points_de_vie_max}")
        elif commande == "boire":
            if "potion de soin" not in inventaire:
                print("Tu n'as pas de potion de soin.")
            elif points_de_vie == points_de_vie_max:
                print("Tu es déjà en pleine forme.")
            else:
                inventaire.remove("potion de soin")
                points_de_vie = min(points_de_vie_max, points_de_vie + 8)
                print(f"Tu bois la potion et récupères des forces.")
                print(f"Il te reste {points_de_vie} points de vie.")
        elif commande == "attaquer":
            if lieu_actuel != "ruines" or adversaire_vaincu:
                print("Il n'y a aucun adversaire à attaquer ici.")
            else:
                jet = random.randint(1, 6)
                degats = jet + (3 if "épée rouillée" in inventaire else 0)
                points_de_vie_adversaire -= degats
                print(f"Tu lances un dé : {jet}.")
                if "épée rouillée" in inventaire:
                    print("Ton épée rouillée ajoute 3 dégâts.")
                print(f"Tu infliges {degats} dégâts au squelette gardien.")

                if points_de_vie_adversaire <= 0:
                    adversaire_vaincu = True
                    print("Le squelette s'effondre en un tas d'os.")
                    print(f"\nVictoire ! Bravo, {nom}, les ruines sont à toi.")
                    break
                else:
                    print(f"Il lui reste {points_de_vie_adversaire} points de vie.")
                    degats_adversaire = random.randint(1, 6)
                    points_de_vie -= degats_adversaire
                    print(f"Le squelette riposte et t'inflige {degats_adversaire} dégâts.")
                    if points_de_vie <= 0:
                        print(f"\nDéfaite... {nom} s'effondre dans les ruines.")
                        break
                    else:
                        print(f"Il te reste {points_de_vie} points de vie.")
        elif commande == "quitter":
            print(f"À bientôt, {nom}.")
            break
        elif commande == "":
            continue
        else:
            print("Commande inconnue. Tape « aide » pour voir les commandes disponibles.")


if __name__ == "__main__":
    main()
