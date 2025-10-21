import sys
tableau_arguments = sys.argv[1:] 
for arguments in tableau_arguments:
   if arguments.isnumeric():
      sys.exit("notnumber")
   print(arguments)

# afficheur d'argument
if not arguments[0].isnumeric() or not arguments[1].isnumeric():
   sys.exit("je veux que des chiffres")