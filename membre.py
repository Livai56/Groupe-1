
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

    #def ajouter_paiement(self, mois, jour):
            #if mois in self.paiments:
                #raise CotisationEnDoubleError('Mois déja payé')
            #else:
                #self.paiments[mois]=jour

    def a_paye(self, mois):
        if mois in self.paiments:
          return True
        else:
            return False

    def role(self):
        return "membre"
    
    def description(self):
        return f"self.nom (self.telephone) -self.role()"

    
  


    
    
    
        




