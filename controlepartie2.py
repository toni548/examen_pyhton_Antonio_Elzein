nombre=int(input("nombre"))
if nombre>0:
    print("le nombre est positif")
elif nombre<0:
    print("le nombre est négatif")
else:print("le nombre est nul")
pairimpaire=int(input("entrez un nombre"))
if  pairimpaire %2 == 0:print("le nombre est pair")
else:print("le nombre est impair")
chaine="Bonjour"
if "a" in chaine:
    print("La lettre 'a' est présente.")
else:
    print("La lettre 'a' est absente.")
resultat = "Python" == "python"
print(resultat)  
if 5 > 3:
    print("5 est supérieur à 3")
else:
    print("5 n'est pas supérieur à 3")
    note = 12  

if note >= 10:
    print("La note est supérieure ou égale à 10.")
else:
    print("La note est inférieure à 10.")
    note = float(input("Entrez la note : "))
if note >= 10:
    print("Admis")
else:
    print("Ajourné")
ge = int(input("Veuillez entrer votre âge : "))
if age >= 18:
    print("Vous êtes majeur !")
else:
    print("Vous êtes mineur !")
    def verifier_mot_de_passe(mot_de_passe):
    if mot_de_passe == "admin123":
        return "Mot de passe correct."
    else:
        return "Mot de passe incorrect."
def verifier_nombre(n):
    if 1 <= n <= 100:
        return True
    else:
        return False
def est_voyelle(caractere):
    voyelles = "aeiouy"
    return caractere in voyelles
caractere = input("Entrez un caractère : ")
if est_voyelle(caractere):
    print(f"{caractere} est une voyelle.")
else:
    print(f"{caractere} n'est pas une voyelle.")
def est_multiple_de_3(nombre):
    return nombre % 3 == 0
nombre = 9
if est_multiple_de_3(nombre):
    print(f"{nombre} est un multiple de 3.")
else:
    print(f"{nombre} n'est pas un multiple de 3.")
a = 10
b = 20
if a == b:
    print("Les deux nombres sont égaux.")
else:
    print("Les deux nombres sont différents.")
a = 10
b = 20
def est_positif_et_pair(nombre):
    return nombre > 0 and nombre % 2 == 0
nombre = 8
if est_positif_et_pair(nombre):
    print(f"{nombre} est strictement positif et pair.")
else:
    print(f"{nombre} n'est pas strictement positif et pair.")
chaine = ""
if not chaine:
    print("La chaîne est vide.")
else:
    print("La chaîne n'est pas vide.")note = float(input("Entrez une note (entre 0 et 20) : "))
if 0 <= note <= 20:
    print("La note est valide.")
else:
    print("La note n'est pas valide.")
nombre = int(input("Entrez un nombre : "))
if nombre > 50 or nombre < 10:
    print("Le nombre est soit supérieur à 50, soit inférieur à 10.")
else:
    print("Le nombre est entre 10 et 50.")
age = int(input("Veuillez entrer votre âge : "))
if age >= 18:
    print("Vous êtes majeur(e) !")
else:
    print("Vous êtes mineur(e) !")
MOT_DE_PASSE_CORRECT = "monSuperMotDePasse"
mot_de_passe = input("Entrez votre mot de passe : ")
age = int(input("Entrez votre âge : "))
if mot_de_passe == MOT_DE_PASSE_CORRECT and age >= 18:
    print("Accès autorisé. Bienvenue !")
else:
    print("Accès refusé. Mot de passe incorrect ou âge insuffisant.")
note = float(input("Entrez la note : "))
if note >= 15:
    print("Excellent")
elif note >= 10:
    print("Moyen")
else:
    print("Insuffisant")