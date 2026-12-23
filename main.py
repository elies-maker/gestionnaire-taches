print("==============================")
print("     GESTIONNAIRE DE TACHES")
print("==============================")

taches = []

def ajouter_tache():
    nouvelle_tache = input("Entrez votre tâche : ")
    taches.append(nouvelle_tache)
    print("Tâche ajoutée avec succès !")

ajouter_tache()

print("\nVos tâches :")
for tache in taches:
    print("-", tache)