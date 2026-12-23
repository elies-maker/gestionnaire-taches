
print("==============================")
print("     GESTIONNAIRE DE TACHES")
print("==============================")

taches = []

def ajouter_tache():
    nouvelle_tache = input("Entrez votre tâche : ")
    taches.append(nouvelle_tache)
    print("Tâche ajoutée avec succès !")

def afficher_taches():
    print("\n--- MES TACHES ---")

    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i, tache in enumerate(taches):
            print(i + 1, "-", tache)

while True:
    print("\n1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")
