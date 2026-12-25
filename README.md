# Groupe-1
espace de codage et d'echange entre les equipes du Groupe 1

## Comprendre le fichier `calculs.py`

Ce fichier contient des fonctions qui servent à calculer des informations sur les membres du groupe. Il est écrit en Python, mais chaque partie peut être comprise avec quelques idées simples.

### Les bases utilisées dans le fichier

- Une **fonction** est une petite machine qui reçoit des informations, fait un travail, puis donne parfois un résultat. Par exemple, `cagnotte(membres, mois)` reçoit une liste de membres et un numéro de mois.
- Une **liste** contient plusieurs éléments. Ici, `membres` est la liste des personnes du groupe.
- Une **variable** donne un nom à une information. Par exemple, `mois` représente le numéro du mois.
- `m` est une variable utilisée pour représenter un membre pendant que le programme parcourt une liste.
- `True` signifie « oui » ou « vrai », tandis que `False` signifie « non » ou « faux ».
- `len(membres)` donne le nombre de membres dans la liste.
- `%` est l’opérateur modulo : il donne le reste d’une division. Par exemple, `7 % 6` vaut `1`.

Le fichier commence par cette ligne :

```python
from membre import COTISATION
```

Elle demande à Python d’utiliser la constante `COTISATION` définie dans le fichier `membre.py`. Pour l'instant, cette constante vaut `5000`. Les montants calculés sont donc exprimés en unités de ce projet.

### Vérifier qu’un mois est valide

```python
def verifier_mois(mois):
```

Cette fonction vérifie que `mois` est un nombre entier compris entre 1 et 6.

```python
if type(mois) is not int or not 1 <= mois <= 6:
```

Cette condition signifie : « si `mois` n'est pas un entier, ou s'il est inférieur à 1 ou supérieur à 6, alors il y a une erreur ».

```python
raise ValueError("Le mois doit être un entier compris entre 1 et 6.")
```

Cette ligne interrompt le programme avec un message d'erreur. Une valeur telle que `-2`, `8`, `2.5` ou `"3"` sera refusée.

Toutes les autres fonctions appellent `verifier_mois(mois)` avant de faire leurs calculs.

### Calculer la cagnotte

```python
def cagnotte(membres, mois):
```

Cette fonction calcule l'argent reçu pour un mois donné.

```python
return COTISATION * sum(m.a_paye(mois) for m in membres)
```

On peut lire cette ligne ainsi :

1. Pour chaque membre `m` de la liste `membres`, on appelle `m.a_paye(mois)`.
2. Cette méthode donne `True` lorsque le membre a payé et `False` lorsqu'il n'a pas payé.
3. Dans une addition, Python considère `True` comme `1` et `False` comme `0`.
4. `sum(...)` additionne donc tous les paiements effectués.
5. Le résultat est multiplié par `COTISATION`.

Si 3 membres ont payé une cotisation de 5000, le calcul est :

```text
5000 * 3 = 15000
```

### Trouver le bénéficiaire

```python
def beneficiaire(membres, mois):
```

Cette fonction retourne le nom du membre qui reçoit les fonds pour le mois demandé.

```python
return membres[(mois - 1) % len(membres)].nom
```

Par exemple, si `mois` vaut 1 et qu'il y a 6 membres :

```text
(1 - 1) % 6 = 0
```

L'index `0` désigne le premier membre de la liste. Pour le mois 2, l'index sera 1, donc le deuxième membre. L'opérateur `%` permet de revenir au début de la liste après le dernier membre.

En Python, les index commencent à zéro :

- index `0` : premier membre ;
- index `1` : deuxième membre ;
- index `2` : troisième membre.

### Calculer les dettes

```python
def dettes(membres, dernier_mois):
```

Cette fonction construit un dictionnaire. Un dictionnaire associe une clé à une valeur :

```python
{m.nom: m.dette(dernier_mois) for m in membres}
```

Cette écriture est une compréhension de dictionnaire : elle crée une ligne pour chaque membre.

Par exemple, avec des noms fictifs, le résultat pourrait ressembler à :

```python
{
    "Alice": 5000,
    "Bob": 0,
    "Chloé": 10000
}
```

Ici, `m.nom` est utilisé comme clé et `m.dette(dernier_mois)` comme valeur.

### Trouver la plus grosse dette

```python
def plus_grosse_dette(membres, dernier_mois):
```

Cette fonction cherche le membre ayant la dette la plus élevée.

```python
membre = max(membres, key=lambda m: m.dette(dernier_mois))
```

`max(...)` cherche la valeur la plus grande dans une liste. Ici, `key=lambda m: ...` explique à Python quoi comparer : pour chaque membre `m`, il faut comparer `m.dette(dernier_mois)`.

Un `lambda` est une petite fonction écrite sur une seule ligne. Elle est utilisée uniquement pour cette recherche.

Enfin :

```python
return membre.nom, membre.dette(dernier_mois)
```

Cette ligne retourne deux informations en même temps : le nom du membre et le montant de sa dette.

### Rappel sur l'utilisation

Avant d'appeler les fonctions de `calculs.py`, il faut avoir une liste de membres contenant les méthodes utilisées :

- `m.a_paye(mois)` pour savoir si un membre a payé ;
- `m.dette(dernier_mois)` pour connaître sa dette ;
- `m.nom` pour connaître son nom.