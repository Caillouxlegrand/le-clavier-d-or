import random





#Menu


print("\033[33mLe Clavier D'or\033[0m")
print ("1 : Nouvelle partie  2 : Charger  3 : Historique des parties ")
M1 = input("")

#new game

if M1 == "1":

#présentation

    print("Bienvenue dans la grande compétiton du" + " \033[33mCLAVIER D'OR !\033[0m")
    print("Les règles sont simples , vous aurez des questions auquels vous devrez répondre sur 5 différents thèmes ! ")
    print("Lorsque que vous obtenez une bonne réponse vous gagner des points pour votre score final et peut etre meme remporter le "+ "\033[33mCLAVIER D' ! \033[0m" )
    Pname = input("Mais dites moi qu'elle est votre nom ? ")
    print(f"{Pname} j'espere que vous etes pret car je vous envoies directement au premier themes de votre aventure !")


#thèmes

Thèmes =[
    {"name": "Anglais" , "questions" : [
        ()
    ]}
    {"name": "Algorithme" ,"questions" : ""}
    {"name": "métier de l'informatique","questions" : ""}
    {"name": "culture générale" ,"questions" : ""}
    {"name": "logique" ,"questions" : ""}
]