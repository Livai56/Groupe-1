from erreurs import CotisationEnDoubleError
# Les constantes

COTISATION = 5000 
PENALITE = 500 
JOUR_LIMITE = 10

# Création de la classe memnbre
class Membre:
    def __init__(self, nom, telephone):
        self.nom= nom
        self.telephone= telephone
        self.paiments= {}

    def ajouter_paiement(self, mois, jour):
            if mois in self.paiments:
                raise CotisationEnDoubleError('Mois déja payé')
            else:
                self.paiments[mois]=jour

    def a_paye(self, mois):
        if mois in self.paiments:
          return True
        else:
            return False

    def role(self):
        return "membre"
    
    def description(self):
        return f"{self.nom} {self.telephone} {self.role()}"

    def nb_retards(self, dernier_mois):
        nombre= 0
        for mois in range (1, dernier_mois +1):
         if self.a_paye(mois) and self.paiments[mois] > JOUR_LIMITE:
             nombre = nombre + 1
        return nombre

    def penalite_par_retard(sef):
        return PENALITE
    
    def mois_impayes(self, derniers_mois):
        return [mois for mois in range (1, derniers_mois+1)
         if not self.a_paye(mois)]
    
    def dette(self, dernier_mois):
        impayes = len(self.mois_impayes(dernier_mois)) * COTISATION
        penalites = self.nb_retards(dernier_mois) * self.penalite_par_retard()
        return impayes + penalites
  
class Responsable(Membre):
    def role(self):
        return "responsable"

    def penalite_par_retard(self):
        return 0
    

    
    
    
        




