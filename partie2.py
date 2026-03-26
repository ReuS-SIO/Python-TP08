# Exo 3
print("---------EXO 3---------")
def ajouter_note(liste:list, note:int):
    """Ajoute une note à une liste. Retourne la liste modifiée"""
    if isinstance(note, int):
        liste.append(note)
        return liste
    else:
        try:
            liste.append(int(note))
            return liste
        except:
            return "Merci d'entrer une note valide."

notes = [1,2,3,4,5]
print(notes)
print(ajouter_note(notes, 16))
print(ajouter_note(notes, "17"))
print(ajouter_note(notes, "dqs"))


# Exo 4
print("---------EXO 4---------")
def compter_sup(liste:list, seuil:int):
    "Retourne le nombre de valeurs strictement supérieures au seuil."
    new_liste = []
    [new_liste.append(n) for n in liste if n > seuil]
    return len(new_liste)

liste = [10,20,30,40,50,60,70,80,90,100]
seuil = 50
print(f'Il y a {compter_sup(liste, seuil)} éléments supérieur à {seuil}.')


# Exo 5
print("---------EXO 5---------")
def multiplier_liste(liste:list, facteur:int):
    """Retourne une nouvelle liste avec chaque valeur multipliée par le facteur."""
    new_liste = []
    [new_liste.append(n * facteur) for n in liste]
    return new_liste
liste = [5,10,15,20,25,30]
print(multiplier_liste(liste, 5))