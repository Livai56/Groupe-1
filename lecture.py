from datetime import date


#Chargement les membres qui permet de retourner la liste des membres dans l'ordre du fichier

def charger_membres(chemin):
    
    membres = []
    #ouvrir le chemin du fichier
    with open(chemin, "r", encoding="utf-8") as fichier:
        #parcourir le fichier
        for ligne in fichier:

            ligne = ligne.strip()

            if not ligne:
                continue

            donnees = ligne.split(";")

            nom = donnees[0]
            telephone = donnees[1]
            role = donnees[2]

            if role.lower() == "responsable":
               membre = Responsable(nom, telephone, role)
            else:
               membre = Membre(nom, telephone, role)

            membres.append(membre)

    return membres
