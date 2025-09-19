nom="Antonio"
print(nom)
age="19"
print(age)
pi=3.14
a=10
b=5
print(a+b)
x=7
y=4
print(x*y)
chaine="Python"
print(len(chaine))
print(str(chaine))
vrai=True
print(type(3.5))
swap1=5
swap2=10
ma_liste=[2,3,4]
print(ma_liste)
deuxieme_element=ma_liste[2]
print(deuxieme_element)
ma_liste[0]=75
print(ma_liste)
ma_liste.insert(2,10)
print(ma_liste)
ma_liste.pop(3)
print(ma_liste)
mon_tuple=(1,2,3)
print(mon_tuple)
personne={"nom":"Antonio",age:"19"}
print(personne)
print(personne["nom"])
print("age modifié:",age)   
personne["ville"]="Puteaux"
print(personne)
personne.pop("age",None)
print(personne)
x=10
x+=1
print(x)
longueur=float(input("Entrer la longeur du rectangle:"))
largeur=float(input("Entrer la largeur du rectangle:"))
aire=longueur*largeur
def calculer_perimetre(cote):
    return cote*4              