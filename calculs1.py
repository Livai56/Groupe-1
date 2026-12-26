"""Calculs de la tontine ecrits"""

from membres1 import COTISATION


def _verifier_mois(mois):
    """Verifie que le mois est un entier entre 1 et 6."""
    if type(mois) is not int or not 1 <= mois <= 6:
        raise ValueError("Le mois doit etre un entier entre 1 et 6")


def cagnotte(membres, mois):
    """Additionne les cotisations payees pendant un mois."""
    _verifier_mois(mois)

    nombre_payeurs = 0
    for membre in membres:
        if membre.a_paye(mois):
            nombre_payeurs += 1

    return COTISATION * nombre_payeurs


def beneficiaire(membres, mois):
    """Choisit le beneficiaire selon le mois et l'ordre de la liste."""
    _verifier_mois(mois)

    # Les listes commencent a l'index 0 : le mois 1 correspond donc a 0.
    # Le modulo (%) recommence au debut si on depasse la fin de la liste.
    position = (mois - 1) % len(membres)
    return membres[position].nom


def dettes(membres, dernier_mois):
    """Renvoie un dictionnaire contenant la dette de chaque membre."""
    _verifier_mois(dernier_mois)

    resultats = {}
    for membre in membres:
        resultats[membre.nom] = membre.dette(dernier_mois)

    return resultats


def plus_grosse_dette(membres, dernier_mois):
    """Renvoie le nom et le montant de la dette la plus elevee."""
    _verifier_mois(dernier_mois)

    if not membres:
        raise ValueError("max() arg is an empty sequence")

    # On compare les dettes une par une et on garde la plus grande trouvee.
    membre_avec_plus_grosse_dette = membres[0]
    for membre in membres[1:]:
        if membre.dette(dernier_mois) > membre_avec_plus_grosse_dette.dette(dernier_mois):
            membre_avec_plus_grosse_dette = membre

    montant = membre_avec_plus_grosse_dette.dette(dernier_mois)

    return membre_avec_plus_grosse_dette.nom, montant
