import sys

arguments = sys.argv[1:]
Finding_Switzerland = arguments

if not len(Finding_Switzerland) == 3:
    sys.exit("Only three argument requested")

for i in Finding_Switzerland:
    if not i.isdigit():
        sys.exit("just number")

if len(Finding_Switzerland) != len(set(Finding_Switzerland)):
    sys.exit("no double")
        
number_suisse = 0
minimal_value = 0

for i in Finding_Switzerland:
    number = int(i)
    if number > minimal_value:
        number_suisse = minimal_value
        minimal_value = number
    if ( number < minimal_value ) and ( number > number_suisse ):
        number_suisse = number
        
print(number_suisse)





