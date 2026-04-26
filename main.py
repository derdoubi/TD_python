# Exercise 1 :
def calculer_sous_total(prix_unitaire, quantite):
    """Calcule le sous-total avec vérification des valeurs positives."""
    if prix_unitaire < 0 or quantite < 0:
        print("Erreur : Le prix et la quantité doivent être positifs.")
        return 0
    return prix_unitaire * quantite

def appliquer_remise(montant, taux_remise=0):
    """Calcule le montant après application de la remise."""
    return montant - (montant * taux_remise / 100)

def calculer_ttc(montant_ht, taux_tva=20):
    """Calcule le montant TTC à partir du montant HT."""
    return montant_ht + (montant_ht * taux_tva / 100)

def menu():
    """Affiche le menu et gère l'interaction utilisateur."""
    while True:
        print("\n--- MENU DE FACTURATION ---")
        print("1. Calculer une facture complète")
        print("2. Afficher le détail du calcul (Dernière saisie)")
        print("3. Quitter le programme")
        
        choix = input("Votre choix : ")

        if choix == "1":
            try:
                # Saisie des données
                p_u = float(input("Entrez le prix unitaire : "))
                qte = float(input("Entrez la quantité : "))
                remise = float(input("Entrez le taux de remise (%) [Défaut 0] : ") or 0)
                tva = float(input("Entrez le taux de TVA (%) [Défaut 20] : ") or 20)

                # Calculs
                sous_total = calculer_sous_total(p_u, qte)
                
                if sous_total > 0:
                    montant_ht = appliquer_remise(sous_total, remise)
                    montant_ttc = calculer_ttc(montant_ht, tva)

                    # Stockage pour l'option 2 (Détail)
                    global derniers_details
                    derniers_details = {
                        "st": sous_total,
                        "rem": remise,
                        "ht": montant_ht,
                        "tva_taux": tva,
                        "ttc": montant_ttc
                    }
                    print(f"\nFacture générée ! Montant total à payer : {montant_ttc:.2f}")
                
            except ValueError:
                print("Erreur : Veuillez saisir des valeurs numériques valides.")

        elif choix == "2":
            # Vérification si une facture a déjà été calculée
            if 'derniers_details' in globals():
                d = derniers_details
                print("\n--- DÉTAILS DE LA FACTURE ---")
                print(f"Sous-total brut : {d['st']:.2f}")
                print(f"Remise appliquée : {d['rem']}%")
                print(f"Montant HT final : {d['ht']:.2f}")
                print(f"TVA ({d['tva_taux']}%)  : {(d['ttc'] - d['ht']):.2f}")
                print(f"MONTANT TTC     : {d['ttc']:.2f}")
                print("-" * 25)
            else:
                print("Aucune donnée disponible. Veuillez d'abord calculer une facture (Option 1).")

        elif choix == "3":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, veuillez recommencer.")

# Lancement du programme
if __name__ == "__main__":
    menu()

# Exercise 2 :

def est_note_valide(note):
    """Vérifie si la note est entre 0 et 20 inclus."""
    return 0 <= note <= 20

def saisir_notes():
    """Demande à l'utilisateur de saisir 10 notes valides."""
    notes = []
    print("Veuillez saisir les 10 notes de la classe (entre 0 et 20) :")
    
    while len(notes) < 10:
        try:
            valeur = float(input(f"Note {len(notes) + 1} : "))
            if est_note_valide(valeur):
                notes.append(valeur)
            else:
                print("❌ Erreur : La note doit être comprise entre 0 et 20.")
        except ValueError:
            print("❌ Erreur : Veuillez entrer un nombre valide.")
            
    return notes

def analyser_notes(liste_notes):
    """Calcule les statistiques de la liste de notes."""
    moyenne = sum(liste_notes) / len(liste_notes)
    max_note = max(liste_notes)
    min_note = min(liste_notes)
    
    admis = len([n for n in liste_notes if n >= 10])
    ajournes = len(liste_notes) - admis
    
    return moyenne, max_note, min_note, admis, ajournes

def mention_classe(moyenne):
    """Renvoie l'appréciation basée sur la moyenne."""
    if moyenne < 10:
        return "Niveau insuffisant"
    elif moyenne < 12:
        return "Niveau passable"
    elif moyenne < 14:
        return "Niveau assez bien"
    elif moyenne < 16:
        return "Niveau bien"
    else:
        return "Niveau très bien"

def main():
    print("=== ANALYSE DES NOTES DE LA CLASSE ===\n")
    
    # Étape 1 : Saisie des données
    notes_classe = saisir_notes()
    
    # Étape 2 : Analyse
    moy, haute, basse, nb_admis, nb_echecs = analyser_notes(notes_classe)
    appreciation = mention_classe(moy)
    
    # Étape 3 : Affichage du bilan
    print("\n" + "="*35)
    print("          BILAN COMPLET")
    print("="*35)
    print(f"Moyenne de la classe : {moy:.2f}/20")
    print(f"Meilleure note       : {haute:.2f}/20")
    print(f"Note la plus faible  : {basse:.2f}/20")
    print("-" * 35)
    print(f"Nombre d'admis (>= 10) : {nb_admis}")
    print(f"Nombre d'ajournés (< 10): {nb_echecs}")
    print("-" * 35)
    print(f"Appréciation globale : {appreciation}")
    print("="*35)

if __name__ == "__main__":
    main()
# Exercise 3 :

def moyenne(*args):
    """
    Calcule la moyenne en utilisant *args. 
    Ignore les valeurs qui ne sont pas entre 0 et 20.
    """
    notes_valides = [n for n in args if 0 <= n <= 20]
    
    if not notes_valides:
        return 0
    
    return sum(notes_valides) / len(notes_valides)

def meilleur_etudiant(**kwargs):
    """
    Identifie l'étudiant avec la meilleure note en utilisant **kwargs.
    """
    if not kwargs:
        return "Aucun étudiant enregistré"
    
    # max() avec l'argument 'key' permet de trouver la clé correspondant à la valeur max
    meilleur = max(kwargs, key=kwargs.get)
    return meilleur

def afficher_resultats(titre, *args, **kwargs):
    """
    Affiche les résultats de manière structurée.
    Accepte un titre, une liste de valeurs (*args) et des détails nommés (**kwargs).
    """
    print(f"\n--- {titre.upper()} ---")
    
    if args:
        print(f"Données brutes : {args}")
        
    for cle, valeur in kwargs.items():
        # Formatage pour remplacer les underscores par des espaces
        nom_propre = cle.replace("_", " ").capitalize()
        print(f"{nom_propre} : {valeur}")

def main():
    # --- Test de la fonction Moyenne (*args) ---
    # On mélange des notes valides, une note hors limite (25) et une négative (-5)
    notes = (12, 15, 9, 18, 25, -5)
    resultat_moyenne = moyenne(*notes)
    
    afficher_resultats(
        "Calcul de la moyenne", 
        *notes, 
        moyenne_calculee=f"{resultat_moyenne:.2f}/20",
        note_explication="Les notes hors [0,20] ont été ignorées"
    )

    # --- Test de Meilleur Étudiant (**kwargs) ---
    etudiants = {
        "Ali": 14,
        "Sara": 17.5,
        "Yassine": 12,
        "Lina": 16
    }
    top_etudiant = meilleur_etudiant(**etudiants)
    
    afficher_resultats(
        "Classement", 
        meilleur_element=top_etudiant,
        nombre_d_eleves=len(etudiants)
    )

    # --- Démonstration directe de la différence ---
    print("\n" + "="*40)
    print("DÉMONSTRATION TECHNIQUE :")
    print("1. *args (Liste) : moyenne(10, 20) ->", moyenne(10, 20))
    print("2. **kwargs (Nommé) : meilleur_etudiant(Jean=10, Paul=20) ->", meilleur_etudiant(Jean=10, Paul=20))
    print("="*40)

if __name__ == "__main__":
    main()

# Exercise 4 :

def ajouter_produit(stock, nom, prix, quantite):
    """Ajoute ou met à jour un produit dans le stock."""
    if prix < 0 or quantite < 0:
        print("❌ Erreur : Le prix et la quantité doivent être positifs.")
        return

    nom = nom.capitalize()
    if nom in stock:
        stock[nom]['quantite'] += quantite
        # On peut aussi mettre à jour le prix si nécessaire
        stock[nom]['prix'] = prix 
        print(f"✅ Quantité mise à jour pour {nom}.")
    else:
        stock[nom] = {'prix': prix, 'quantite': quantite}
        print(f"✅ Produit '{nom}' ajouté au stock.")

def rechercher_produit(stock, nom):
    """Recherche et affiche les détails d'un produit."""
    nom = nom.capitalize()
    if nom in stock:
        p = stock[nom]
        valeur_totale = p['prix'] * p['quantite']
        print(f"\n--- Détails pour {nom} ---")
        print(f"Prix unitaire : {p['prix']} MAD")
        print(f"Quantité :      {p['quantite']}")
        print(f"Valeur totale : {valeur_totale} MAD")
    else:
        print(f"⚠️ Le produit '{nom}' n'existe pas dans le stock.")

def vendre_produit(stock, nom, quantite):
    """Diminue la quantité en stock après une vente."""
    nom = nom.capitalize()
    if nom not in stock:
        print(f"⚠️ Erreur : Le produit '{nom}' est introuvable.")
    elif quantite > stock[nom]['quantite']:
        print(f"⚠️ Stock insuffisant ! (Disponible : {stock[nom]['quantite']})")
    elif quantite <= 0:
        print("⚠️ La quantité à vendre doit être supérieure à 0.")
    else:
        stock[nom]['quantite'] -= quantite
        print(f"✅ Vente effectuée. Nouveau stock de {nom} : {stock[nom]['quantite']}")

def valeur_stock(stock):
    """Calcule la valeur totale monétaire du stock."""
    total = sum(item['prix'] * item['quantite'] for item in stock.values())
    return total

def afficher_stock(stock):
    """Affiche l'intégralité du stock de façon lisible."""
    if not stock:
        print("\n📭 Le stock est vide.")
        return

    print(f"\n{'Produit':<15} | {'Prix':<10} | {'Quantité':<10} | {'Total':<10}")
    print("-" * 55)
    for nom, infos in stock.items():
        total_p = infos['prix'] * infos['quantite']
        print(f"{nom:<15} | {infos['prix']:<10.2f} | {infos['quantite']:<10} | {total_p:<10.2f}")

def main():
    mon_stock = {}

    while True:
        print("\n--- GESTION DE STOCK ---")
        print("1. Ajouter un produit")
        print("2. Rechercher un produit")
        print("3. Vendre un produit")
        print("4. Afficher tout le stock")
        print("5. Afficher la valeur totale du stock")
        print("6. Quitter")

        choix = input("Votre choix : ")

        try:
            if choix == "1":
                nom = input("Nom du produit : ")
                prix = float(input("Prix unitaire : "))
                qte = int(input("Quantité : "))
                ajouter_produit(mon_stock, nom, prix, qte)

            elif choix == "2":
                nom = input("Nom du produit à rechercher : ")
                rechercher_produit(mon_stock, nom)

            elif choix == "3":
                nom = input("Nom du produit vendu : ")
                qte = int(input("Quantité vendue : "))
                vendre_produit(mon_stock, nom, qte)

            elif choix == "4":
                afficher_stock(mon_stock)

            elif choix == "5":
                total = valeur_stock(mon_stock)
                print(f"\n💰 Valeur totale du stock : {total:.2f} MAD")

            elif choix == "6":
                print("Fermeture du programme. Au revoir !")
                break
            else:
                print("❌ Option invalide.")

        except ValueError:
            print("❌ Erreur de saisie : Veuillez entrer des nombres valides pour le prix et la quantité.")

if __name__ == "__main__":
    main()