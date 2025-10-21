import sys

arguments = sys.argv[1:]

if not len(arguments) == 1:
    sys.exit("Error !  incorrect arguments number")

argument = arguments[0]

if not argument.isnumeric():
    sys.exit("only whole numbers")

square_root = int(argument)

if square_root == 0:
    sys.exit("only whole numbers")

chiffre_neutre = 1

while chiffre_neutre * chiffre_neutre <= square_root:
    chiffre_neutre += 0.000001

radicande = round(chiffre_neutre, 5)
print(radicande) 

 



