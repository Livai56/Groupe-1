"""Programme principal de la tontine"""

from lecture import charger_membres, charger_cotisations
from calculs import cagnotte, beneficiaire, dettes , plus_grosse_dette


def demander_mois():
    """Demande a l'utilisateur un mois valide entre 1 et 6."""
    try:
        texte_saisi = input("Mois (1 a 6) : ")
        mois = int(texte_saisi)

        if not 1 <= mois <= 6:
            raise ValueError

        return mois
    except ValueError:
        print("Erreur : saisissez un mois entier entre 1 et 6.")
        return None


def main():
    """Charge les donnees puis affiche le menu jusqu'a la sortie."""
    try:
        membres = charger_membres("membres.csv")

        if not membres:
            print("Erreur : aucun membre dans membres.csv.")
            return

        lignes_rejetees = charger_cotisations("cotisations.csv", membres)
    except FileNotFoundError as erreur:
        print(f"Fichier absent : {erreur.filename}")
        return
    except (OSError, UnicodeError, ValueError) as erreur:
        print(f"Erreur de lecture : {erreur}")
        return

    print(f"Membres charges : {len(membres)}")
    print(f"Lignes rejetees : {len(lignes_rejetees)}")

    while True:
        print("\n1. Liste des membres")
        print("2. Cagnotte et beneficiaire d'un mois")
        print("3. Dettes a un mois donne")
        print("4. Lignes rejetees")
        print("5. Plus grosses dettes d'un mois")
        print("0. Quitter")

        try:
            choix = input("Votre choix : ").strip()

            if choix == "0":
                print("Au revoir !")
                return

            elif choix == "1":
                for membre in membres:
                    print(membre.description())
                    accord = input("Voulez-vous continuer a rechercher ? (o/n) : ").strip().lower()
                    if accord != "o":
                        return

            elif choix == "2":
                mois = demander_mois()
                if mois is not None:
                    montant_cagnotte = cagnotte(membres, mois)
                    nom_beneficiaire = beneficiaire(membres, mois)
                    print(f"Cagnotte : {montant_cagnotte} F")
                    print(f"Beneficiaire : {nom_beneficiaire}")
                    accord = input("Voulez-vous continuer a rechercher ? (o/n) : ").strip().lower()
                    if accord != "o":
                        return

            elif choix == "3":
                mois = demander_mois()
                if mois is not None:
                    dettes_par_membre = dettes(membres, mois)
                    for nom, montant_dette in dettes_par_membre.items():
                        print(f"{nom} : {montant_dette} F")
                        accord = input("Voulez-vous continuer a rechercher ? (o/n) : ").strip().lower()
                        if accord != "o":
                            return

            elif choix == "4":
                if lignes_rejetees:
                    numeros_en_texte = []
                    for numero in lignes_rejetees:
                        numeros_en_texte.append(str(numero))
                    texte_lignes = ", ".join(numeros_en_texte)
                else:
                    texte_lignes = "aucune"
                print("Lignes rejetees :", texte_lignes)
                accord = input("Voulez-vous continuer a rechercher ? (o/n) : ").strip().lower()
                if accord != "o":
                    return

            elif choix == "5":
                mois = demander_mois()
                if mois is not None:
                    grosse_dette = plus_grosse_dette(membres, mois)
                    print(f"Plus grosse dette : {grosse_dette} F")
                    accord = input("Voulez-vous continuer a rechercher ? (o/n) : ").strip().lower()
                    if accord != "o":
                        return

            else:
                print("Choix inconnu. Reessayez en saisissant un chiffre entre 0 et 5.")

        except (EOFError, KeyboardInterrupt):
            print("\nFin du programme.")
            return
        except (ValueError, OSError) as erreur:
            print(f"Erreur : {erreur}")


# Cette condition lance le menu seulement si main.py est execute directement.
if __name__ == "__main__":
    main()
