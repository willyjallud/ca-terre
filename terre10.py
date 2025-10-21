import sys

arguments = sys.argv[1:]

if len(arguments) != 1:
    sys.exit("Only one argument requested")

argument = arguments[0]

if not argument.isnumeric():
    sys.exit("just number")

number = int(argument)

if number < 2:
    sys.exit("Non, " + str(number) +" n'est pas un nombre premier.")

for i in range(2, number):
    if number % i == 0:
        sys.exit("Non, " + str(number) +" n'est pas un nombre premier.")
else:
    print("oui, "+ str(number) +" est un nombre premier.") 





  