import sys
arguments = sys.argv[1:]

if not len(arguments) == 1:
   sys.exit("tu ne me la mettres pas a l'envers.")

argument = arguments[0]

if not argument.lstrip("-").isnumeric():
   sys.exit("tu ne me la mettres pas a l'envers.")

number = int(argument)

is_pair = False
if number % 2 == 0:
   is_pair = True
   
if is_pair:
   print("paire")

else:
   print("impaire")
