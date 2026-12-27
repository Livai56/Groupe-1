# lecture.py
import re
from datetime import date
from erreurs import *
from membre import *

# Cette fonction fait le chargement des membres et retorune la liste des membres dans l'ordre du fichier
def charger_membres(chemin):
    
    membres = []
    #ouvrir le chemin du fichier
    with open(chemin, "r", encoding="utf-8") as fichier:
        
        #sauter la première ligne d'entête
        next(fichier)
        #parcourir le fichier ligne par ligne 
        for ligne in fichier:

            ligne = ligne.strip()

            if not ligne:
                continue

            donnees = ligne.split(";")

            nom = donnees[0]
            telephone = donnees[1]
            role = donnees[2]

            if role.lower() == "responsable":
               membre = Responsable(nom, telephone)
            else:
               membre = Membre(nom, telephone)

            membres.append(membre)

    return membres



# Cette fonction permet d'analyser une ligne de cotisation en faisant la véfication V1 à V4
# et retourne le tuple (membre, mois, jour)

def analyser_ligne(ligne, membres_par_nom):
    
    #Suppression des espaces au début et à la fin
    champs = [champ.strip() for champ in ligne.strip().split(";")]

    #V1 : La ligne doit contenir exactement 3 champs *********************************
    if len(champs) != 3:
        raise LigneInvalideError()

    nom, date_str, montant_str = champs
   
    #V2 : Vérification du format de la date ******************************************
    if not re.fullmatch(r"\d+-\d+-\d+", date_str):
        raise DateInvalideError()

    try:
        annee, mois, jour = map(int, date_str.split("-"))
        date_cotisation = date(annee, mois, jour)

    except ValueError:
        raise DateInvalideError()

    #La date doit être comprise entre le 1er janvier et le 30 juin 2026 inclus.
    if not (date(2026, 1, 1) <= date_cotisation <= date(2026, 6, 30)):
        raise DateInvalideError()

    #V3: Le nom doit être identique à celui d'un membre *****************************
    if nom not in membres_par_nom:
        raise MembreInconnuError()

    membre = membres_par_nom[nom]

    #V4: Le montant doit être un nombre entier égal à 5000 *************************
    if not re.fullmatch(r"[+-]?\d+", montant_str):
       raise MontantInvalideError()

    montant = int(montant_str)

    if montant != 5000:
        raise MontantInvalideError()

    # Retour du tuple demandé
    return (membre, mois, jour)
    

# Cette fonction enregistre chaque versement valide avec ajouter_paiement, 
# et retourne la liste croissante des numéros des lignes rejetées
def charger_cotisations(chemin, membres):
    
    lignes_rejetees = []

    # Dictionnaire permettant de retrouver un membre à partir de son nom exact.

    membres_par_nom = { membre.nom: membre for membre in membres }

    # Ensemble des couples (nom du membre, mois) pour détecter les cotisations en double.

    versements_enregistres = set()

    with open(chemin, "r", encoding="utf-8", newline="") as fichier:

        for numero, ligne in enumerate(fichier, start=1):

            # L'en-tête est à la ligne 1
            if numero == 1:
                continue

            # Ignorer les lignes vides ou contenant seulement des espaces.
            if not ligne.strip():
                continue

            try:

                # Validation V1 à V4
                membre, mois, jour = analyser_ligne(ligne, membres_par_nom)

                # V5 : Vérifier si le membre a déjà payé pour le même mois.

                cle = (membre.nom, mois)

                if cle in versements_enregistres:
                    raise CotisationEnDoubleError()

                # Enregistrement du paiement valide
                membre.ajouter_paiement(membre, mois, jour)

                # Mémoriser uniquement après un enregistrement réussi : le premier versement est conservé.
                versements_enregistres.add(cle)

            except (LigneInvalideError, DateInvalideError,MembreInconnuError,MontantInvalideError,CotisationEnDoubleError):
                lignes_rejetees.append(numero)
                
            except (ValueError, TypeError, IndexError, KeyError):
                # On rejette la ligne sans interrompre le traitement du fichier.
                lignes_rejetees.append(numero)

            except Exception:
                # Toute autre erreur est également isolée de la ligne concernée.
                lignes_rejetees.append(numero)

    # Retourner les numéros de lignes rejetées
    return sorted(lignes_rejetees)
