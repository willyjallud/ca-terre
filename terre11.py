import sys
argument = sys.argv[1:]

if not len(argument) == 1:
    sys.exit("Only one argument requested")

heure = argument[0]

if not heure[:2].isdigit() or not heure[3:].isdigit() or not heure[2] == ":": 
    sys.exit("error, time format")

heures = int(heure[:2])
minutes = int(heure[3:])

if heures > 23:
    sys.exit("error, time format")
if minutes > 59:
    sys.exit("error, time format")

if minutes < 10:
    minutes = f"{0}{minutes}"
    
if heures < 12:
    if heures == 0:
        heures += 12
        print(f"{heures}{":"}{minutes}{"AM"}")
    else:
        print(f"{heures}{":"}{minutes}{"AM"}")

else:
    heures > 11
    if heures == 12:
        print(f"{heures}{":"}{minutes}{"PM"}")
    else:   
        heures -= 12
        print(f"{heures}{":"}{minutes}{"PM"}")







