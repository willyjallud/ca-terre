import sys

arguments = sys.argv[1:]

if not len(arguments) == 2:
    sys.exit("Error! Incorrect number of arguments")

for argument in arguments:
   if not argument.isnumeric():
      sys.exit("just number")

number = int(arguments[0])
power = int(arguments[1])

suprise_guest = number

for loop in range(power-1):
    result = suprise_guest * number
    suprise_guest = result
print(result)
