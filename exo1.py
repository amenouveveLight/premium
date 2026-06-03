# algo gestion de bourse 
nb_candidats=int(input(" veiller saisir l' effectif des candidats"))
for i in range(nb_candidats) :
    nom =input("nom du candidats")
    age =int(input("age du candidat"))
    moyenne= float(input("entrer la moyenne suur 20"))
    if moyenne >-1 and moyenne< 21:
        print("moyenne accepté")
    else :
        print("veiller saisir moyenne sur 20")
        moyenne= input("entrer la moyenne suur 20: ")
    while True :
     print("choisir entre 1-a redoublé et 2- n'a jamais redoublé")
     choix = input("saisir votre choix: ")
     if choix == "1" or choix == "2":
        print("choix accepté ") 
        break
if moyenne>= 12 and age<= 25 and choix==2:
          if moyenne>=12 and moyenne<14:
            print("Bourse Standard ")
          elif  moyenne>=14 and moyenne<16:
            print("Bourse Mérite ")
          else   :
               moyenne>=16
               print("Bourse excellence ")
else:
         print("vous n' etes pas éligible")

        
       

    
        
        