"""Lecture des fichiers CSV et verification des cotisations."""

from datetime import date

from erreurs import (
    TontineError,
    LigneInvalideError,
    DateInvalideError,
    MembreInconnuError,
    MontantInvalideError,
)
from membre import Membre, Responsable, COTISATION


def charger_membres(chemin):
    """Lit les membres du fichier et renvoie une liste d'objets Membre."""
    membres = []

    with open(chemin, encoding="utf-8") as fichier:
        # La premiere ligne contient les titres des colonnes.
        next(fichier, None)

        for ligne in fichier:
            if not ligne.strip():
                continue

            # Le point-virgule separe les trois informations de la ligne.
            champs = []
            morceaux = ligne.rstrip("\n").split(";")
            for morceau in morceaux:
                champs.append(morceau.strip())
            nom, telephone, role = champs

            if role.lower() == "responsable":
                nouveau_membre = Responsable(nom, telephone)
            else:
                nouveau_membre = Membre(nom, telephone)

            membres.append(nouveau_membre)

    return membres


def analyser_ligne(ligne, membres_par_nom):
    """Verifie une ligne de paiement et renvoie le membre, le mois et le jour."""
    champs = []
    morceaux = ligne.strip().split(";")
    for morceau in morceaux:
        champs.append(morceau.strip())

    if len(champs) != 3:
        raise LigneInvalideError("Trois champs attendus")

    texte_date = champs[0]
    nom = champs[1]
    texte_montant = champs[2]

    # La date attendue est composee de trois nombres separes par des tirets.
    morceaux_date = texte_date.split("-")

    try:
        if len(morceaux_date) != 3:
            raise ValueError

        for partie in morceaux_date:
            if not partie.isdecimal():
                raise ValueError

        annee = int(morceaux_date[0])
        mois = int(morceaux_date[1])
        jour = int(morceaux_date[2])

        # date(...) verifie aussi que le jour existe dans le mois indique.
        date_valide = date(annee, mois, jour)

        debut_periode = date(2026, 1, 1)
        fin_periode = date(2026, 6, 30)
        if not debut_periode <= date_valide <= fin_periode:
            raise ValueError
    except (ValueError, OverflowError):
        raise DateInvalideError("Date incorrecte") from None

    if nom not in membres_par_nom:
        raise MembreInconnuError("Membre inconnu")

    try:
        montant = int(texte_montant)
        if montant != COTISATION:
            raise ValueError
    except ValueError:
        raise MontantInvalideError("Montant incorrect") from None

    membre = membres_par_nom[nom]
    return membre, mois, jour


def charger_cotisations(chemin, membres):
    """Ajoute les paiements valides et renvoie les numeros de lignes rejetees."""
    membres_par_nom = {}
    for membre in membres:
        membres_par_nom[membre.nom] = membre

    lignes_rejetees = []

    with open(chemin, encoding="utf-8") as fichier:
        # On ignore la ligne qui contient les titres des colonnes.
        next(fichier, None)

        # La premiere ligne de donnees porte le numero 2 dans le fichier.
        for numero_ligne, ligne in enumerate(fichier, start=2):
            if not ligne.strip():
                continue

            try:
                membre, mois, jour = analyser_ligne(ligne, membres_par_nom)
                membre.ajouter_paiement(mois, jour)
            except TontineError:
                # Toutes les erreurs prevues invalident la ligne entiere.
                lignes_rejetees.append(numero_ligne)

    return lignes_rejetees
