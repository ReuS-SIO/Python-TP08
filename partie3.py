THE_LISTE = [5,55,4,3,8,9,1,2,22,22,8] # Je l'utilise pour plusieurs exos

# Exo 6 (partie a)
print("---------EXO 6---------")
def filtrer_pairs(liste:list):
    """Retourne une liste contenant uniquement les nombres pairs."""
    new_liste = []
    [new_liste.append(n) for n in liste if n % 2 ==0]
    return new_liste
print(filtrer_pairs(THE_LISTE))


# Exo 7 (partie a)
print("---------EXO 7---------")
def inverser_liste(liste:list):
    """Retourne la liste inversée."""
    return liste[::-1]
print(inverser_liste(THE_LISTE))


# Exo 8 (partie a)
print("---------EXO 8---------")
def somme_indices_pairs(liste:list):
    """Somme les éléments aux indices pairs"""
    return sum(n for n in liste if n % 2 == 0)
print(somme_indices_pairs(THE_LISTE))


# Exo 9 (partie a)
print("---------EXO 9---------")
def supprimer_doublons(liste:list):
    """Retourne une liste sans doublons."""
    return list(set(liste))
print(supprimer_doublons(THE_LISTE))


# Exo 10 (partie a)
print("---------EXO 10---------")
def deux_plus_grands(liste:list) -> tuple:
    """Retourne les deux (tuple) plus grandes valeurs de la liste."""
    m1 = max(liste)
    liste.remove(m1)
    m2 = max(liste)
    return m1, m2
print(deux_plus_grands(THE_LISTE))


print("========= PARTIE B =========")

# Exo 6 ? (partie b)
print("---------EXO 6 ?---------")
def afficher_mot_cache(mot: str, lettres_trouvees: list):
    [print('_ ' if l not in lettres_trouvees else l, end="") for l in mot]
afficher_mot_cache("python", ["p", "o"])

def afficher_mot_cacheV2(mot:str, lettres_trouvees:list):
    """Version qui return le texte (pour le dernier exo)"""
    return "".join(str("_ ") if c not in lettres_trouvees else c for c in mot)

# Exo 7 (partie b)
print("\n---------EXO 7---------")
def lettre_dans_mot(mot:str, lettre:str):
    if lettre in mot:
        return True
    return False
print(lettre_dans_mot("python", "p"))
print(lettre_dans_mot("python", "z"))



# Exo 8 (partie b)
print("\n---------EXO 8---------")
def ajouter_lettre(liste:list, lettre:str):
    """Ajouter la lettre seulement si elle n'est pas déjà dans la liste. Retourne la liste mise à jour."""
    if lettre not in liste:
        liste.append(lettre)
    return liste
lettres = ["p", "o"]
print(ajouter_lettre(lettres, "p"))
print(ajouter_lettre(lettres, "y"))


# Exo 9 (partie b)
print("\n---------EXO 9---------")
def mot_complet(mot:str, lettres_trouvees:list):
    mot_liste = list(mot)
    if len(set(mot_liste)) == len(set(lettres_trouvees)):
        mot_liste = list(set(mot_liste)).sort()
        lettres_trouvees = list(set(lettres_trouvees)).sort()
        # print(f"[DEBUG1]: {lettres_trouvees} ||| {mot_liste}")
        if mot_liste == lettres_trouvees:
            return True
    return False
print(mot_complet("python", ["p", "y", "t", "h", "o", "n"]))
print(mot_complet("python", ["b", "t", "s", "-", "s", "i", "o", "2", "0","2","5"]))


# Exo 10 (partie b)
print("\n---------EXO 10---------")
from random import choice
wordlist = ["Reseau", "Serveur", "Programmation", "Securite", "Virtualisation", "Systeme", "Linux", "Windows", "Script", "Algorithmique", "Developpement", "Application", "Cloud", "Firewall", "Maintenance", "Support", "VirtualBox", "Python", "SQL"]
answer = choice(wordlist).lower()
found_letters = []
rounds = len(answer) + 10
# for i in range(0, rounds):
#     user_guess = input(f"\n[{i+1}/{rounds}] Entrez une lettre : ")
#     if lettre_dans_mot(answer, user_guess):
#         found_letters = ajouter_lettre(found_letters, user_guess)
#         # print(f"[DEBUG2]: {answer} -- {found_letters}")
#         if mot_complet(answer, found_letters):
#             print(f"Bravo, vous avez trouvé(e) le mot {answer} en {i+i} essaies !")
#             break
#     if i == rounds-1:
#         print(f"Vous n'avez pas trouvé(e) le mot {answer} dans le nombre d'essaies impartie. Dommage...")
#     else:
#         afficher_mot_cache(answer, found_letters)


# Exo BONUS 1
print("\n---------EXO BONUS 1---------")
def gerer_erreur(mot, lettre, vies):
    if lettre not in mot:
        if vies > 0:
            vies -= 1
        else:
            return 0
    return vies
print(gerer_erreur("python", "z", 5))
print(gerer_erreur("python", "p", 5))
print(gerer_erreur("python", "z", 0))

# Exo BONUS 2
print("\n---------EXO BONUS 2---------")
def afficher_etat(mot, lettres_trouvees, lettres_testees):
    afficher_mot_cache(mot, lettres_trouvees)
    print(f"Lettres testées : {lettres_testees}")


# Exo BONUS 3
print("\n---------EXO BONUS 3---------")
def lettre_deja_proposee(lettre, lettres_testees):
    if lettre in lettres_testees:
        return True
    return False


# Exo BONUS 4
print("\n---------EXO BONUS 4---------")
# Je l'avais déjà implémenté dans mon code base
def choisir_mot(liste_mots):
    return choice(liste_mots)

# Exo BONUS 5
print("\n---------EXO BONUS 5---------")
def lettres_restantes(mot, lettres_trouvees):
    return len(list(mot)) - len(lettres_trouvees) 
print(lettres_restantes("python", ["p", "o"])) 

###############
# Exo BONUS 6 #
###############
print("\n---------EXO BONUS 6---------")
# Réimplémentation de la logique du jeu avec les nouvelles fonctions. 
from time import sleep
wordlist = ["Reseau", "Serveur", "Programmation", "Securite", "Virtualisation", "Systeme", "Linux", "Windows", "Script", "Algorithmique", "Developpement", "Application", "Cloud", "Firewall", "Maintenance", "Support", "VirtualBox", "Python", "SQL"]
answer = choisir_mot(wordlist).lower()
found_letters = []
lettres_testees = []
encrypted_word_str = f"Mot à trouver: {afficher_mot_cacheV2(answer, found_letters)}"
current_mssages = [encrypted_word_str, f"MANCHE 0 / {rounds}"]
rounds = min(len(answer) + 10, 20) # Limiter à max 20 essaies
vies = rounds

def clean_print(status_text:str, messages:list):
    """Return (str) un jolie message de status de partie"""
    def right_formatted_text(string:str, row_lenght:int):
        """retourne la string original + les éspaces nécéssaire pour aligner les bordures*"""
        spaces = row_lenght - len(string)
        return f"{string + " " * spaces}"
    headers = f"""
╔══════════════════════════════════════════════════════════════╗
║                       {right_formatted_text(status_text, 39)}║
╠══════════════════════════════════════════════════════════════╣\n"""
    body_elements = [f"║{' ' * 62}║\n"]
    for message in messages:
        body_elements.append(f"║     {right_formatted_text(message, 57)}║\n")
    body_elements.append(f"╚{'═' * 62}╝\n") # Dernière ligne
    message = f"{headers}{''.join(row for row in body_elements)}"
    print(message)

for i in range(0, rounds):
    encrypted_word_str = f"Mot à trouver: {afficher_mot_cacheV2(answer, found_letters)}"
    print("\n" * 10)
    clean_print(
        f"MANCHE {i + 1 } / {rounds}",
        current_mssages
    )
    user_guess = input(f"\nEntrez une lettre : ").strip()
    if len(user_guess) > 1:
        current_mssages = [encrypted_word_str, "Vous devez entrer un seul caractère !"]
        continue
    if lettre_deja_proposee(user_guess, lettres_testees):
        current_mssages = [encrypted_word_str, f"Vous avez déjà esséyé cette lettre !", "Comme vous êtes tête en l'air, voici les lettres",  f"que vous avez déjà proposé: {', '.join(m for m in lettres_testees)}"]
        continue
    lettres_testees.append(user_guess)
    gerer_erreur(answer, user_guess, vies)
    if lettre_dans_mot(answer, user_guess):
        found_letters = ajouter_lettre(found_letters, user_guess)
        encrypted_word_str = f"Mot à trouver: {afficher_mot_cacheV2(answer, found_letters)}"
        # print(f"[DEBUG2]: {answer} -- {found_letters}")
        if mot_complet(answer, found_letters):
            current_mssages = [encrypted_word_str, f"Bravo, vous avez trouvé(e)", f"le mot {answer}", f"en {i+i} essaies !"]
            break
        current_mssages = [encrypted_word_str, "", f"Bravo ! La lettre '{user_guess}' est bien dans le mot à trouver."]
    else:
        current_mssages = [encrypted_word_str, f"Hé non... La lettre {user_guess}", "n'est pas dans le mot à trouver :'("]
    if i == rounds-1:
        current_mssages = [encrypted_word_str, "Perdu... Vous n'avez pas trouvé(e) le", f"mot '{answer}' dans le nombre d'essaies impartie.", "Dommage... je sais que vous pouvez le faire !"]
        break
    
    sleep(0.5)
print("\n" * 10)
clean_print(status_text="Partie terminée", messages=current_mssages)

# SKELETON
# ╔══════════════════════════════════════════════════════════════╗
# ║                       STATUS PARTIE                          ║
# ╠══════════════════════════════════════════════════════════════╣
# ║                      _ _ _ _ _ _                             ║
# ║ MESSAGE1                                                     ║
# ║ MESSAGE2                                                     ║
# ║ MESSAGE3                                                     ║
# ╚══════════════════════════════════════════════════════════════╝