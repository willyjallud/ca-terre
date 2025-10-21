import sys

argument = sys.argv[1:]

if not len(argument) == 1:
    sys.exit("Erreur ! nombre d'argument incorrect.")

argument = argument[0]    

if argument.isnumeric():
    sys.exit("Erreur ! veuillez ne rentrer que des caractères")

chaine_inverse = ""

for i in argument:
    chaine_inverse = i + chaine_inverse 

print(chaine_inverse)


#chaine = "Bonjour"
#chaine_inverse = ""

#for i in range(len(chaine) - 1, -1, -1):
    #chaine_inverse += chaine[i]

#print(chaine_inverse)




















