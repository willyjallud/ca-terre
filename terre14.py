import sys

arguments = sys.argv[1:]

if len(arguments) < 2:
    sys.exit("Two minimum numbers")

for i in arguments:
    if not i.replace("-","").isdigit():
        sys.exit("Just number")

previous_number = int(arguments[0])

for i in arguments[1:]:
    next_number = int(i)
    if next_number == previous_number:
        sys.exit("Error, identical numbers !")
    if next_number > previous_number:
        previous_number = next_number
    else:
        sys.exit("Error, numbers not sorted !")    

print("Okay, numbers sorted")

        

