SEUIL = 10.0
notes = []

while True:
    entree = input("Entrez une note (0-20) ou 'stop' : ").strip()
    if entree.lower() == "stop":
        break

    try:
        note = float(entree)
    except ValueError:
        print("Valeur incorrecte, merci d'entrer un nombre.")
        continue

    if note < 0 or note > 20:
        print("Note hors plage (doit être entre 0 et 20).")
        continue

    notes.append(note)

for index, note in enumerate(notes, start=1):
    statut = "Admis" if note >= SEUIL else "Refusé"
    print(f"Étudiant {index} : note {note} -> {statut}")

if notes:
    moyenne = sum(notes) / len(notes)
    print(f"Moyenne générale : {moyenne:.2f}")