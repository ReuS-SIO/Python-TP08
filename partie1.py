print("---------EXO 1---------")
notes = [5,9,12,16,20]
print(f"Toutes les notes: {notes}")
print(f"La somme des notes: {sum(notes)}")
print(f"La moyenne des notes : {sum(notes) / len(notes)}")

# Exo 2
print("---------EXO 2---------")
nombres = [2,13,9,41,7,9,12,17,8,21,3,39]
[print(n, end=' ') for n in nombres if n % 2 == 0]
print()
[print(n, end=' ') for n in nombres if n > 10]
print(f"\nLa note maximale est {max(nombres)}.")