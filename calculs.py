from membre import COTISATION

def verifier_mois(mois):
    # Verifie si le mois est un entier compris entre 1 et 6
    # si non leve une exception ValueError sera lance
    if type(mois) is not int or not 1 <= mois <= 6:
        raise ValueError("Le mois doit être un entier compris entre 1 et 6.")

def cagnotte(membres, mois):
    # Verifie si le mois est valide
    # Calcule la cagnotte pour un mois donné en multipliant la cotisation par le nombre de membres qui ont payé pour ce mois
    verifier_mois(mois)
    return COTISATION * sum(m.a_paye(mois) for m in membres)

def beneficiaire(membres, mois):
    # Verifie si le mois est valide
    # Retourne le nom du membre qui est le bénéficiaire pour un mois donné en utilisant l'index du mois modulo le nombre de membres
    verifier_mois(mois)
    return membres[(mois - 1) % len(membres)].nom

def dettes(membres, dernier_mois):
    # Verifie si le dernier mois est valide
    # Retourne un dictionnaire avec les noms des membres comme clés et leurs dettes pour le dernier mois comme valeurs
    verifier_mois(dernier_mois)
    return {m.nom: m.dette(dernier_mois) for m in membres}

def plus_grosse_dette(membres, dernier_mois):
    # Verifie si le dernier mois est valide
    # Retourne le nom du membre qui a la plus grosse dette pour le dernier mois
    verifier_mois(dernier_mois)
    membre = max(membres, key=lambda m: m.dette(dernier_mois))
    return membre.nom, membre.dette(dernier_mois)