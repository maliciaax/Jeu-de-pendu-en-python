# -*- coding: utf-8 -*-
"""
Created on Mon Oct 17 14:42:40 2022

@author: GAUTHIER
"""

#Julie,Léonie,Malicia



#on crée toutes les listes nécessaires
mot=[]
motcaché=[]
mauvais=[]
vie=11


#on demande d'entrer un mot

motcaché=input("entrez un mot \n")


#on crée assez d'espace entre la suite du programme pour que les joueurs puissent chercher sans voir le mot rentré

print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")


#toutes les lettres seront remplacées par des tirets

for i in range (len(motcaché)):
    mot.append("_")
print(mot)


#boucle pour comparer la lettre tapée et le mot caché

while vie>0 and list(motcaché)!=mot:
    boubou=False
    a=input("entrer une lettre \n")
    for i in range (len(motcaché)):
        if motcaché[i]==a:
            mot[i]=a
            boubou=True

    if boubou==False:
            mauvais.append(a)
            vie=vie-1
            print("vous avez perdu une vie. Il vous en reste",vie)
            print(mot)

            #on dessine le pendu

            if vie==10:
                print("_______\n")
            if vie==9:
                print ("   |\n   |\n   |\n   |\n   |\n___|___\n ")
            if vie==8:
                print ("  __________________\n   |\n   |\n   |\n   |\n   |\n___|___ \n")
            if vie==7:
                print ("  __________________\n   |/\n   |\n   |\n   |\n   |\n___|___ \n")
            if vie==6:
                print ("  __________________\n   |/         |\n   |\n   |\n   |\n   |\n___|___ \n")
            if vie==5:
                print ("  __________________\n   |/         |\n   |          O\n   |\n   |\n   |\n___|___ \n")
            if vie==4:
                print ("  __________________\n   |/         |\n   |          O\n   |          |\n   |          |\n   |\n   |\n___|___ \n")
            if vie==3:
                print ("  __________________\n   |/         |\n   |          O\n   |         /|\n   |          |\n   |\n   |\n___|___ \n")
            if vie==2:
                print ("  __________________\n   |/         |\n   |          O\n   |         /|\ \n   |          |\n   |\n   |\n___|___ \n")
            if vie==1:
                print ("  __________________\n   |/         |\n   |          O\n   |         /|\ \n   |         /|\n   |\n   |\n___|___ \n")
            if vie==0:
                print ("  __________________\n   |/         |\n   |          O\n   |         /|\ \n   |         /|\ \n   |\n   |\n___|___ \n")




#si la lettre entrée est correcte on renvoie "la lettre et correcte"

    elif boubou==True:
        print("la lettre et correcte")
        print(mot)


#si on a trouvé toujtes les lettres du mot on renvoie le bon mot et "Vous avez trouvé le mot!"
if vie>0:
    print(motcaché,"est bien",mot)
    print("Vous avez trouvé le mot!")

#si on a pas pu finir le mot ça renvoie "Game Over"

else:
    print("Game Over")