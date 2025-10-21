import sys

arguments = sys.argv[1:]

if not len(arguments) == 2:
   sys.exit("tu ne me la mettres pas a l'envers.")

for argument in arguments:
   if not argument.isnumeric():
      sys.exit("just number")

dividend = int(arguments[0])
divisor = int(arguments[1])

if (dividend < divisor) or divisor == 0:
   sys.exit("erreur")

resultat_entier = (dividend / divisor)
resultat_reste = (dividend % divisor)

if type(resultat_entier) == float:
   new_resultat = ""
   for i in str(resultat_entier):
      if i == ".":break  
      new_resultat += i   
   
   print("resultat:",new_resultat)
   print("reste:", resultat_reste)

else:
   print("resultat:", resultat_entier)
   print("reste:", resultat_reste)



