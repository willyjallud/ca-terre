import sys

arguments = sys.argv[1:]

if not len(arguments) == 1:
    sys.exit("Error! Incorrect number of arguments.")

argument = arguments[0]

if argument.isnumeric():
    sys.exit("just characters")


string = argument
number_of_characters = 0
for char in string:
    number_of_characters += 1
print(number_of_characters)
