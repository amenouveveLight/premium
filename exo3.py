import os
import json
from datetime import datetime

# --- CONFIGURATION ---
FICHIER_SAUVEGARDE = "historique_comptes.txt"
FICHIER_COMPTES = "comptes_data.json"

def charger_comptes():
    if os.path.exists(FICHIER_COMPTES):
        with open(FICHIER_COMPTES, "r") as f:
            return json.load(f)
    return {
           "Courant": 0.0,
            "Épargne": 0.0,
            "Tmoney": 0.0, 
            "Flooz": 0.0}

def sauvegarder_comptes(comptes):
    with open(FICHIER_COMPTES, "w") as f:
        json.dump(comptes, f)

def log_transaction(message):
    maintenant = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open(FICHIER_SAUVEGARDE, "a") as f:
        f.write(f"{maintenant} | {message}\n")
def afficher_historique(nom_du_compte):
    print(f"\n--- 2 DERNIÈRES TRANSACTIONS ({nom_du_compte.upper()}) ---")
    if not os.path.exists(FICHIER_SAUVEGARDE):
        print("Aucun historique disponible.")
        return
    
    with open(FICHIER_SAUVEGARDE, "r") as f:
        lignes = f.readlines()
        
        # On ne garde que les lignes qui contiennent le nom du compte sélectionné
        historique_filtre = [l for l in lignes if nom_du_compte in l]
        
        # On prend les 2 dernières parmi celles filtrées
        derniere_lignes = historique_filtre[-2:]
        
        if not derniere_lignes:
            print(f"Aucune transaction pour le compte {nom_du_compte}.")
        else:
            for ligne in derniere_lignes:
                print(ligne.strip())
    print("--\n")
# --- PROGRAMME PRINCIPAL ---
comptes = charger_comptes()
print("Bienvenue sur Ak Light Solution")
password = int(input("Définissez votre mot de passe : "))
tentative = 0
while tentative < 3:
    mot_de_passe = int(input("\nEntrez votre mot de passe : "))
    if mot_de_passe == password:
        while True:
            print("\n--- MENU PRINCIPAL ---")
            print(f"1- Courant ({comptes['Courant']} Fcfa)")
            print(f"2- Épargne ({comptes['Épargne']} Fcfa)")
            print(f"3- Tmoney  ({comptes['Tmoney']} Fcfa)")
            print(f"4- Flooz   ({comptes['Flooz']} Fcfa)")
            print("5- Quitter")

            choix = input("Choisir un compte : ")
            if choix == "5": break

            noms = {"1": "Courant", "2": "Épargne", "3": "Tmoney", "4": "Flooz"}
            nom_sel = noms.get(choix)

            if nom_sel:
                print(f"\n- GESTION {nom_sel.upper()} ")
                print("1- Dépôt / 2- Historique / 3- Transfert Externe / 4- Transfert Interne")
                opt = input("Option : ")

                if opt == "1":
                    m = float(input("Montant à déposer : "))
                    comptes[nom_sel] += m
                    sauvegarder_comptes(comptes)
                    log_transaction(f"DEPOT: +{m}F sur {nom_sel}")
                    print("Succès !")
                elif opt =="2":
                      afficher_historique(nom_sel)
                elif opt =="3": 
                    num = input("Numéro du destinataire : ")
                    nom= input("veillez saisir nom du detinateur: ")
                    m = float(input("Montant : "))
                    if comptes[nom_sel] >= m:
                        comptes[nom_sel] -= m
                        sauvegarder_comptes(comptes)
                        log_transaction(f"ENVOI EXTERNE: {m}F vers {num} depuis {nom_sel}")
                        print("Merci d'avoir effectuer ce transfère à",nom, "!")
                    else: print("Solde insuffisant.")

                elif opt == "4": 
                    print("Vers quel compte ? 1-Courant, 2-Épargne, 3-Tmoney, 4-Flooz")
                    vers = noms.get(input("Destination : "))
                    if vers and vers != nom_sel:
                        m = float(input(f"Montant à transférer vers {vers} : "))
                        if comptes[nom_sel] >= m:
                            comptes[nom_sel] -= m
                            comptes[vers] += m
                            sauvegarder_comptes(comptes)
                            log_transaction(f"TRANSFERT INTERNE: {m}F de {nom_sel} vers {vers}")
                            print(f"Transfert de {m}F effectué !")
                        else: print("Solde insuffisant.")
                    else: print("Destination invalide.")
        break
    else:
        tentative += 1
        print(f"Erreur. Reste {3-tentative} tentatives.")

if tentative == 3: print("Service bloqué. Contactez le 5555.")

