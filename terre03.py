import sys

alpha = ""

argument = sys.argv
lettre = argument[1] 
lettre = ord(lettre)
if lettre < 123:
   for lettre in range(lettre, 123):
      alpha += chr(lettre)   

print(alpha)
