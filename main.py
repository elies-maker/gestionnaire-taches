
print("==============================")
print("     GESTIONNAIRE DE TACHES")
print("==============================")

taches = []

def ajouter_tache():
    nouvelle_tache = input("Entrez votre tâche : ")

    taches.append({
        "nom": nouvelle_tache,
        "terminee": False
    })

    print("Tâche ajoutée avec succès !")

def afficher_taches():
    print("\n--- MES TACHES ---")

    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i, tache in enumerate(taches):
            statut = "Terminée" if tache["terminee"] else "En cours"
            print(i + 1, "-", tache["nom"], "-", statut)

def terminer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche terminée : "))
    except ValueError:
        print("Veuillez entrer un nombre.")
        return

    if 1 <= numero <= len(taches):
        taches[numero - 1]["terminee"] = True
        print("Tâche terminée !")
    else:
        print("Numéro invalide.")

def supprimer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à supprimer : "))
    except ValueError:
        print("Veuillez entrer un nombre.")
        return

    if 1 <= numero <= len(taches):
        taches.pop(numero - 1)
        print("Tâche supprimée !")
    else:
        print("Numéro invalide.")



while True:
    print("\n1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Terminer une tâche")
    print("4. Supprimer une tâche")
    print("5. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        terminer_tache()
    elif choix == "4":
        supprimer_tache()
    elif choix == "5":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")
