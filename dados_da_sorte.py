from random import randint
import time

escolha1 = int(input("Escolha1:"))
escolha2 = int(input("Escolha1:"))

dado1= randint(1,6)
dado2= randint(1,6)
tentativas=0

while (dado1 != escolha1) or (dado2 != escolha2):
    tentativas += 1
    dado1 = randint(1, 6)
    dado2 = randint(1, 6)

    if (dado1 == escolha1) & (dado2 == escolha2):
        break

print(f"\nNúmero de tentativas:{tentativas}, Dado1: {dado1}, Dado2: {dado2}")